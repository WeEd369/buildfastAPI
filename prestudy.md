## API是什么
构建API，就是定义并搭建起一套对话规则，让交互能转化为程序与网页，设备等的通信。对API的理解，一定程度上可以类比为单片机的串口通信，只是从较简单的UART协议到HTTP/HTTPS协议，数据格式是json，传输介质是网络
## FastAPI带来了什么
FastAPI 是一个现代、快速（高性能）的 Web 框架，用于构建 API，基于 Python 3.7+ 版本，利用标准的 Python 类型提示来实现自动生成文档和数据验证。它的设计目标是简化 API 的开发过程，同时提供高性能和易用性。
FastAPI 的主要特点包括：
1. 高性能：基于 Starlette 和 Pydantic，性能优秀。
2. 简单易用：利用 Python 的类型提示，减少样板代码，提高开发效率。
3. 自动生成文档：内置支持 OpenAPI 和 JSON Schema，自动生成交互式 API 文档（如 Swagger UI 和 ReDoc）。
4. 数据验证：使用 Pydantic 进行数据验证和序列化，确保数据的正确性。
5. 异步支持：原生支持异步编程，适合处理高并发请求。
6. 可扩展性强：支持中间件、依赖注入等高级功能，便于构建复杂应用。
FastAPI 适用于构建各种类型的应用程序，特别是需要高性能和快速开发的 API 服务，如微服务架构、数据处理服务等。

## 环境准备
1. 安装Python 3.7+
2. 创建并激活虚拟环境
   ```bash
   python -m venv venv
   .\venv\Scripts\activate   
   ```
3. 安装FastAPI和Uvicorn
   ```bash
   pip install fastapi uvicorn
   ```
   # 用uv管理所有步骤：安装，运行，更新
   uv是一个强大的依赖管理工具，可以简化Python项目的依赖管理和环境配置。它结合了pip和virtualenv的功能，提供了一种更现代化的方式来管理项目的依赖关系。
   ```bash
    pip install uv
    ```
    接下来就能使用uv命令来管理Python项目，再不用pip和venv了
    uv python list — 列出uv支持的python版本
    uv python install cpython3.12 — 安装某个python版本 (3.12)
    uv run -p 3.12 xxx.py — 使用特定版本python运行xxx.py
    uv run -p 3.12 python — 运行python交互界面
    uv run xxx.py— 使用系统python或当前工程的虚拟环境运行xxx.py
    uv init — 创建工程
    uv add pydantic_ai — 添加依赖 (pydantic_ai)
    uv tree — 打印依赖树
    uv remove pydantic_ai — 删除依赖
    uv build — 编译工程

## HTTP 网络请求 (初探)

初步理解客户端 (Client) 和服务器 (Server) 的概念。
学会使用 requests 库的 requests.get() 方法来从一个 URL 获取数据。
推荐教程：B站视频：HTTP是什么？<https://www.bilibili.com/video/BV1zb4y127JU/ >
# 协议·是为了实现数据传输、功能控制而约定的 “通用规则集合
<!-- 比如USB 协议（通用串行总线协议）,蓝牙协议（BLE),WiFi 协议；物联网场景低功耗、远距离通信的LoRa 协议例：自动驾驶场景车载数据传输低延迟、高可靠性的以太网 AVB 协议，51 单片机常用的 UART 串口协议,HTTP,HTTPS也是协议 -->
# 两个对象：服务端与客户端，服务端持续等待客户端发起请求并作出回复
一次交流由客户端向服务端通过网络发起请求报文开始，到服务端向客户端返回响应报文结束，默认的持久连接直到客户端发送Connection：close首部结束
<!--                         请求报文                           响应报文
起始行                 |<方法> <请求URL（地址）> <版本>    |<版本> <状态码> <原因短语>
<首部> -资源的属性和条件|<请求首部>                        |<响应首部>
                                                         |<主体> -->
<!-- 状态码：2xx 成功 3xx 重定向  4xx 客户端错误   5xx 服务端错误 -->
# TCP/IP网络通信层级划分：应用层（HTTP所属层）  传输层（TCP✔和UDP所属层）  网际层   网络接口层
<!-- cookie是一种节省服务端资源实现保存客户端信息的方式，在首部加上cookie信息即可 -->
   
## 构建起一个API
 # 步骤 1：导入 FastAPI
    from fastapi import FastAPI
 # 步骤 2：创建 FastAPI 实例
    app = FastAPI() // 创建 FastAPI 实例，实例将是构建的所有 API 的主要交互对象

 # 步骤 3：定义路径（或端点或路由）操作
 /*这里的「操作」指的是一种 HTTP「方法」。每一种方法对应一种对资源的操作。具有在docs中自动生成交互式文档栏目的功能，兼具自动化报错与数据格式校验（写在函数参数的类型声明中）的功能与对应错误显示
常见的 HTTP 方法有：
POST 能够创建资源，
GET  能够读取资源，
PUT  能够更新资源，
DELETE 能够删除资源，
...以及更少见的几种：

OPTIONS 能够描述目标资源的通信选项
HEAD  能够获取资源的元信息，元信息是资源的描述信息，身份证与说明书
PATCH 能够对资源进行部分更新
TRACE 能够回显服务器收到的请求，主要用于测试或诊断
 */

    @app.get("/url")   // 定义根路径的 GET 请求处理函数“/”后面的内容填URL
/*这里的@app.get("/url")是一个装饰器，装饰器是一种特殊的函数，它可以在不修改被装饰函数代码的前提下，给被装饰（@）函数添加额外的功能。 在这个例子中，@app.get("/url")装饰器的作用是将下面定义的函数注册为处理对指定URL路径的GET请求的处理函数。当有客户端发送GET请求到该URL路径时，FastAPI框架会调用这个被装饰的函数来处理请求并返回响应。
*/
    async def root(): // 异步函数处理请求,返回一个简单的 JSON 响应,异步函数是一种非阻塞的函数，非阻塞：不用完成才能执行下一语句，可以在等待时释放控制权，提高并发性能
        return {"message": "Hello World"}

## 运行API
在终端中运行以下命令来启动 Uvicorn 服务器，并指定 FastAPI 应用实例：
```bash
uvicorn main:app --reload
```
这里的 main 是你的 Python 文件名（不带 .py 扩展名），app 是你创建的 FastAPI 实例的名称。--reload 选项用于在代码更改时自动重新加载服务器，适合开发环境使用。
## 访问API
打开浏览器，访问 http://127.0.0.1:8000/url，你应该会看到如下的 JSON 响应：
```json
{
    "message": "Hello World"
}
```
而在 http://127.0.0.1:8000/docs，可以访问自动生成的交互式API文档。进行功能验证
## 函数编写的技巧：类型声明
在 FastAPI 中，函数参数的类型声明不仅有助于代码的可读性，还能让 FastAPI 自动生成数据验证和文档
    @app.get("/items/{item_id}")
    async def read_item(item_id: int):
        return {"item_id": item_id}
在这个例子中，item_id 参数被声明为 int 类型，这意味着 FastAPI 会自动将传入的路径参数转换为整数类型，并在请求无效时返回适当的错误响应。（数据校验）
## 创建数据模型
使用 Pydantic 创建数据模型，以便更好地管理请求和响应的数据结构
```python
from fastapi import FastAPI
from pydantic import BaseModel

class Item(BaseModel): // 定义数据模型
    name: str // 必须字段 name，类型为字符串
    description: str | None = None // 可选字段 description，类型为字符串或 None，默认值为 None
    price: float // 必须字段 price，类型为浮点数
    tax: float | None = None // 可选字段 tax，类型为浮点数或 None，默认值为 None
app = FastAPI()


@app.post("/items/")
async def create_item(item: Item): // 定义路径操作，接收 Item 类型的请求体#（）中内容的意义
    return item
```
这里我们定义了一个数据模型Item，当客户端发送POST请求到/items/路径时，FastAPI会自动将请求体解析为Item实例，并进行数据验证是否具有所有的必需字段和正确的类型。如果验证通过，函数将返回该Item实例作为响应。必要时还能自动转换数据类型

另一种是在响应中进行数据处理
    @app.post("/items/")
    async def create_item(item: Item):
        item_dict = item.dict()
        if item.tax is not None:
         price_with_tax = item.price + item.tax
         item_dict.update({"price_with_tax": price_with_tax})
      return item_dict
直接更新返回的字典，添加计算后的字段price_with_tax

## 请求体 Set类型
Set 类型用于表示一组唯一的元素集合，适合需要确保数据不重复的场景
    class Item(BaseModel):
        name: set[str] // name 是一个字符串集合，确保每个名称都是唯一的
    …………
还有数据类型frozenset能够创建不可变的集合
    class Item(BaseModel):
        name: frozenset[str] // name 是一个不可变的字符串集合，一旦创建就不能修改
## RESTful API设计原则
RESTful API设计原则强调资源的表示和操作，通常使用HTTP方法来表示对资源的操作
1. 资源表示：每个资源都有一个唯一的URL，例如 /items/{item_id} 表示一个特定的物品资源
2. 使用HTTP方法：使用GET、POST、PUT、DELETE等HTTP方法来表示对资源的操作
3. 无状态性：每个请求都应该包含所有必要的信息，服务器不应保存客户端的状态
4. 使用标准的HTTP状态码：使用200、201、400、404等状态码来表示请求的结果
5. 支持多种数据格式：通常使用JSON作为数据交换格式，但也可以支持XML等其他格式
6. 分页和过滤：对于大量数据，支持分页和过滤以提高性能和用户体验
7. 版本控制：通过URL或HTTP头部来管理API的版本，以便于维护和升级

##  实现API 接口
 # 错误处理：
 对于所有通过 volunteer_id 操作的接口，如果未找到对应 ID 的资源，必须返回 HTTP 404 Not Found 状态码。
 # GET /volunteers - 获取所有志愿者信息
功能：读取 data.json 文件，并返回其中包含的所有志愿者对象列表。
    import json
    from fastapi import FastAPI

    app = FastAPI()

    @app.get("/volunteers")
    async def get_volunteers():
        with open("data.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            if not data:
                data = {"name": "", "id": 0, "hours": []}  //处理空文件情况
        return data

 # POST /volunteers - 添加一名新志愿者
功能：接收客户端提交的 JSON 数据，经过验证后，将其添加至 data.json 文件。
要求：必须使用 Pydantic 模型来定义请求体的数据结构。
    from pydantic import BaseModel

    class Volunteer(BaseModel):
        name: str
        age: int
        skills: list[str]

    @app.post("/volunteers")
    async def add_volunteer(volunteer: Volunteer):
        with open("data.json", "r+", encoding="utf-8") as file:
            data = json.load(file)
            data.append(volunteer.dict())
            file.seek(0)
            json.dump(data, file, ensure_ascii=False, indent=4)
        return {"message": "Volunteer added successfully"}
## 查找————进行操作型有固定的格式：遍历键值对匹配
 # GET /volunteers/{volunteer_id} - 获取指定 ID 的单个志愿者信息。
由URL 路径参数volunteer_id从data.json文件中查找并返回对应的志愿者信息
   
    @app.get("/volunteers/{volunteer_id}")
    async def get_volunteer(volunteer_id: int):
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            for volunteer in data:
                if volunteer.get("id") == volunteer_id:
                    return volunteer
        return {"error": "Volunteer not found"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除数据失败：{str(e)}")

 # PUT /volunteers/{volunteer_id} - 更新指定 ID 的志愿者信息。
    @app.put("/volunteers/{volunteer_id}")
    async def update_volunteer(volunteer_id: int, updated_volunteer: Volunteer):
    try:
        with open("data.json", "r+", encoding="utf-8") as file:
            data = json.load(file)
            for index, volunteer in enumerate(data):
                if volunteer.get("id") == volunteer_id:
                    data[index] = updated_volunteer.dict()
                    file.seek(0)
                    json.dump(data, file, ensure_ascii=False, indent=4)
                    return {"message": "Volunteer updated successfully"}
        return {"error": "Volunteer not found"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除数据失败：{str(e)}")
 # DELETE /volunteers/{volunteer_id} - 删除指定 ID 的志愿者。
@app.delete("/volunteers/{volunteer_id}",summary="根据ID删除单个志愿者")
async def delete_volunteer(volunteer_id: int):
    try:
        with open(DATA_FILE, "r+", encoding="utf-8") as file:
            data = json.load(file)
            delete_index = None
            for idx, volunteer in enumerate(data):
                if volunteer["id"] == volunteer_id:
                    delete_index = idx
                    break           
            if delete_index is None:
                raise HTTPException(status_code=404, detail=f"志愿者ID {volunteer_id} 不存在")           
            # 删除数据 data.pop(index索引) 根据索引删除指定的元素并返回该元素
            deleted = data.pop(delete_index)
            # 清空文件并写入
            file.seek(0)
            file.truncate()
            json.dump(data, file, ensure_ascii=False, indent=4)       
        return {"message": "志愿者删除成功", "data": deleted}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除数据失败：{str(e)}")

## 综合构建起程序
 # 找到对应元素：键值对对应["jian"] == value
 # 排错
   # HTTPException 用于处理 HTTP 异常情况，返回适当的状态码和错误信息
   # JSONDecodeError 用于捕获 JSON 解析错误，处理文件损坏等情况
   # UnicodeDecodeError 用于捕获编码错误，确保文件是 UTF-8 编码
   # 通用异常捕获，返回完整的异常信息，便于调试和排错
    except HTTPException:
        raise
    except json.JSONDecodeError as e:
        # 捕获JSON语法错误（比如括号不匹配、逗号多余）
        raise HTTPException(
            status_code=500,
            detail=f"数据文件损坏（JSON语法错误）：{str(e)}。请检查data.json的格式是否正确。"
        )
    except UnicodeDecodeError as e:
        # 捕获编码错误（比如文件不是UTF-8编码）
        raise HTTPException(
            status_code=500,
            detail=f"文件编码错误：{str(e)}。请确保data.json是UTF-8编码。"
        )    
    except Exception as e:
        # 其他未知错误，返回完整异常信息
        raise HTTPException(
            status_code=500,
            detail=f"删除失败：{str(e)}（异常类型：{type(e).__name__}）"
        )


# .gitignore 内容

venv/
__pycache__/
*.pyc
.vscode/
.python-version
uv.lock
    





