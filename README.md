# SilverGuard OCR API

SilverGuard OCR API 面向血压计屏幕数字识别场景，提供受控的图片识别接口。模型权重、训练数据、训练流程和核心识别实现均保留在私有环境中，不随本仓库发布。

## 当前状态

- 私有 Beta 已部署，公网健康检查与鉴权路径已验证
- 公开仓库仅提供接口约定和调用示例
- API 地址公开，访问密钥只向获准测试者单独提供
- 不用于诊断、治疗或替代专业医疗建议

## 产品体验边界

iOS App 的“扫一扫”是端侧实时取景、自动抽帧、连续 OCR 和跨帧稳定确认，稳定后自动输出读数，不需要用户按快门。当前公开 API 是受控的单图片识别接口，不等同于 App 的连续扫一扫，因此不提供容易造成误解的网页 Demo。

## 识别结果

血压识别成功时返回：

- `systolic`：收缩压
- `diastolic`：舒张压
- `pulse`：脉搏
- `confidence`：结果置信度
- `request_id`：请求追踪编号

任何识别结果都应由用户核对后再保存或使用。

## 快速调用

设置服务地址与访问密钥：

```bash
export SILVERGUARD_API_BASE_URL="https://101.133.169.249"
export SILVERGUARD_API_KEY="your-issued-key"
```

然后运行：

```bash
python -m pip install -r examples/requirements.txt
python examples/python_client.py /path/to/blood-pressure-monitor.jpg
```

完整接口约定见 [openapi.yaml](openapi.yaml)。

不带密钥的健康检查可用于确认服务在线：

```bash
curl https://101.133.169.249/healthz/silverguard
```

识别结果为 `uncertain` 或 `needs_confirmation: true` 时必须人工复核；即使返回 `success`，保存前也应由用户核对设备屏幕。

项目当前验证结果与适用边界见 [EVALUATION.md](EVALUATION.md)。

## 申请测试权限

请使用仓库中的 **Access Request** 模板提交申请，说明使用场景、预计请求量与数据处理要求。请勿在 Issue 中上传患者照片、医疗记录、身份证明或任何访问密钥。

## 隐私与安全

- 上传图片只用于完成本次识别
- 不使用用户图片训练模型，除非另行取得明确授权
- 客户端不得在日志、Issue 或公开链接中暴露访问密钥
- 服务端应配置速率限制、请求大小限制和访问审计

安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。

## 知识产权

本仓库不包含模型权重、数据集或核心推理实现。示例客户端可用于接入 SilverGuard OCR API；模型及服务端实现保留全部权利。详见 [TERMS.md](TERMS.md)。
