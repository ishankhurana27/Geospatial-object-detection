import torch, sys
print("python:", sys.executable)
print("torch:", torch.__version__)
print("torch.version.cuda:", torch.version.cuda)
print("torch.cuda.is_available():", torch.cuda.is_available())
print("torch.cuda.device_count():", torch.cuda.device_count())
try:
    print("device name:", torch.cuda.get_device_name(0))
    x = torch.tensor([1.0]).to("cuda")
    print("tensor.device:", x.device)
except Exception as e:
    print("cuda check error:", e)
