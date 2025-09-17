import torch

# PyTorch 版本
print("PyTorch 版本:", torch.__version__)

# CUDA 是否可用
print("CUDA 可用:", torch.cuda.is_available())

# 编译 PyTorch 时使用的 CUDA 版本
print("编译时的 CUDA 版本:", torch.version.cuda)

# 如果有 GPU，打印 GPU 信息
if torch.cuda.is_available():
    print("GPU 名称:", torch.cuda.get_device_name(0))
    print("当前 CUDA 运行时版本:", torch.version.cuda)
