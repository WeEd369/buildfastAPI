import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path

app = FastAPI(title="志愿者管理 API")

DATA_FILE = Path("data.json")


def init_data_file():
    if not DATA_FILE.exists():
        # 默认数据（ID统一为int类型，与模型和接口参数一致）
        default_volunteers = [
            {"id": 101, "name": "张三", "hours": 25},
            {"id": 102, "name": "李四", "hours": 40},
            {"id": 103, "name": "王五", "hours": 18},
        ]
        # 写入文件
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(default_volunteers, f, ensure_ascii=False, indent=4)
        print("数据文件不存在，已初始化默认志愿者数据")
    else:
        print("数据文件已存在，跳过初始化")


init_data_file()


@app.get("/volunteers", summary="获取所有志愿者信息")
async def get_volunteers():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            volunteers = json.load(f)  # 加载 JSON 数据到 volunteers 列表
        return {"data": volunteers} # 显示志愿者信息
    except FileNotFoundError:
        print("未找到数据文件，初始化空 volunteers 列表")
        volunteers = [
            {"id": 101, "name": "张三", "hours": 25},
            {"id": 102, "name": "李四", "hours": 40},
            {"id": 103, "name": "王五", "hours": 18},
        ]  # 初始化空数据结构
        return {"data": volunteers}
    except Exception as e: # 抛出404异常，下同
        raise HTTPException(status_code=404, detail=f"读取数据失败：{str(e)}")


class volunteer(BaseModel):
    id: int
    name: str
    hours: int


@app.post("/volunteers", summary="添加新的志愿者信息")
async def add_volunteer(volunteer: volunteer):
    try:
        with open(DATA_FILE, "r+", encoding="utf-8") as file:
            data = json.load(file)

            for existing in data:
                if existing["id"] == volunteer.id:
                    raise HTTPException(
                        status_code=400, detail=f"志愿者ID {volunteer.id} 已存在"
                    )

            # 添加新志愿者（模型转字典直接存入）
            data.append(volunteer.dict())
            # 清空文件并写入新数据
            file.seek(0)
            file.truncate()
            json.dump(data, file, ensure_ascii=False, indent=4)

        return {"message": "志愿者添加成功", "data": volunteer.dict()}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"写入数据失败：{str(e)}")


@app.get("/volunteers/{volunteer_id}", summary="根据ID获取单个志愿者")
async def get_volunteer(volunteer_id: int):
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        for volunteer in data:
            if volunteer["id"] == volunteer_id:
                return {"data": volunteer}
        raise HTTPException(status_code=404, detail=f"志愿者ID {volunteer_id} 不存在")
    except HTTPException:
        raise  # 直接抛出404异常
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"读取数据失败：{str(e)}")


@app.put("/volunteers/{volunteer_id}", summary="根据ID更新单个志愿者")
async def update_volunteer(volunteer_id: int, updated_volunteer: volunteer):
    try:
        with open(DATA_FILE, "r+", encoding="utf-8") as file:
            data = json.load(file)

            # 查找要更新的志愿者索引
            update_index = None  # 初始化为 None
            for idx, volunteer in enumerate(data):
                if volunteer["id"] == volunteer_id:
                    update_index = idx  # 找到对应ID的索引,索引是一个整数
                    break

            if update_index is None:
                raise HTTPException(
                    status_code=404, detail=f"志愿者ID {volunteer_id} 不存在"
                )

            # 更新数据
            data[update_index] = updated_volunteer.dict()
            # 清空文件并写入
            file.seek(0) # 用seek把焦点移动到文件开头
            file.truncate() # 清空文件内容
            json.dump(data, file, ensure_ascii=False, indent=4)

        return {"message": "志愿者信息更新成功", "data": updated_volunteer.dict()}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"更新数据失败：{str(e)}")


@app.delete("/volunteers/{volunteer_id}", summary="根据ID删除单个志愿者")
async def delete_volunteer(volunteer_id: int):
    try:
        with open(DATA_FILE, "r+", encoding="utf-8") as file:
            data = json.load(file)

            # 查找要删除的志愿者索引
            delete_index = None
            for idx, volunteer in enumerate(data):
                if volunteer["id"] == volunteer_id: # 键值对对应
                    delete_index = idx # 把索引赋值给delete_index用于删除
                    break

            if delete_index is None:
                raise HTTPException(
                    status_code=404, detail=f"志愿者ID {volunteer_id} 不存在"
                )

            # 删除数据
            deleted = data.pop(delete_index)
            # 清空文件并写入
            file.seek(0)
            file.truncate()
            json.dump(data, file, ensure_ascii=False, indent=4)

        return {"message": "志愿者删除成功", "data": deleted}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"删除数据失败：{str(e)}")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
