# 面向DevOps持续交付的智能网关WEB自动化测试设计与实施（完整项目）

本项目面向毕业设计任务书，构建了一个**可运行的 Mock CPE 智能网关 Web 管理平台 + 自动化测试框架 + CI/CD 示例流水线**，覆盖：

- Web UI 场景页：登录、控制台、网络配置、固件升级、固件制品、升级任务；
- API/路由自动化回归（pytest）；
- Web 自动化测试样例（Selenium，可扩展到 200+ 用例）；
- 硬件控制模拟层（重启 / TFTP 刷机 / 抓包）；
- Jenkins 流水线示例（Install → API Regression → Web Regression）。

---

## 1. 与任务书要求的对应关系

- **DevOps 持续交付**：提供 Jenkinsfile、nightly 回归脚本、自动测试执行入口；
- **自动化测试平台**：采用 Flask + pytest + Selenium 形成 Web 自动化体系；
- **硬件控制集成**：`hardware/mock_relay.py` 封装重启、刷机、抓包动作；
- **多模块流程贯通**：固件命名校验 → 制品登记 → 升级任务 → 回归检查；
- **可扩展性**：页面结构、测试目录、CI 目录、脚本目录均已标准化。

---

## 2. 技术栈

- Python 3.10+
- Flask 3.x
- pytest
- Selenium
- Jenkins Pipeline（示例）

---

## 3. 目录结构

```text
DevOps_2/
├─ app/
│  ├─ __init__.py
│  ├─ templates/
│  │  ├─ base.html
│  │  ├─ login.html
│  │  ├─ dashboard.html
│  │  ├─ network.html
│  │  ├─ upgrade.html
│  │  ├─ firmware.html
│  │  └─ jobs.html
│  └─ static/css/style.css
├─ tests/
│  ├─ api/test_health.py
│  └─ web/test_pages.py
├─ hardware/mock_relay.py
├─ scripts/nightly.py
├─ ci/Jenkinsfile
├─ requirements.txt
├─ pytest.ini
└─ run.py
```

---

## 4. Windows 11 运行步骤（详细）

### 4.1 安装前置软件

1. 安装 Python 3.10 或以上（勾选 Add Python to PATH）。
2. 安装 Git for Windows。
3. （可选，Web 自动化需要）安装 Google Chrome 与对应版本 ChromeDriver。

### 4.2 拉取并进入项目

```powershell
git clone <你的仓库地址>
cd DevOps_2
```

### 4.3 创建虚拟环境并安装依赖

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4.4 启动 Web 平台

```powershell
python run.py
```

浏览器访问：
- 登录页：http://127.0.0.1:5000/login
- 控制台：http://127.0.0.1:5000/dashboard
- 网络配置：http://127.0.0.1:5000/network
- 固件升级：http://127.0.0.1:5000/upgrade
- 固件制品：http://127.0.0.1:5000/firmware
- 升级任务：http://127.0.0.1:5000/jobs

### 4.5 运行自动化测试

#### API 回归测试

```powershell
pytest tests/api
```

#### Web 自动化测试（Selenium）

> 需要先启动 Flask，并确保 ChromeDriver 可执行文件在 PATH 中。

```powershell
pytest tests/web
```

### 4.6 运行 Nightly 回归模拟

```powershell
python scripts/nightly.py
```

该脚本会串行执行：抓包 → 重启设备 → TFTP 刷机，模拟夜间回归关键链路。

---

## 5. 页面设计说明（按你提供的界面风格落地）

本项目严格采用你给出的蓝白科技风：

- 顶栏 + 左侧导航固定布局；
- 主体为卡片式信息面板；
- 各业务页均包含标题横幅、成功提示、表单/状态摘要；
- 页面文案与业务流程命名与截图一致（网络配置、固件升级、制品管理、升级任务）。

---

## 6. 指标达成与扩展建议

为满足“2小时内 200+ 用例、覆盖率≥95%、多型号零脚本适配”等指标，建议在现有框架基础上扩展：

1. 引入 Page Object Model（POM）与数据驱动（YAML/Excel）；
2. 增加设备参数化层（型号、固件、接口协议）；
3. 集成 Allure 报告、失败重跑、并行执行（pytest-xdist）；
4. 对接真实继电器/电源控制板与抓包服务；
5. 在 Jenkins/GitLab CI 加入定时 nightly 与门禁阈值。

---

## 7. 交付清单

- 可运行 Web 管理平台（Mock CPE）
- 自动化测试工程（API + Web）
- 硬件动作模拟模块
- CI/CD 流水线样例
- 可直接用于毕业论文“系统实现与实验验证”章节的工程基线

