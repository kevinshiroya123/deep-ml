import torch


def forward_bf16(model, x):
    with torch.amp.autocast(
        device_type=x.device.type,
        dtype=torch.bfloat16
    ):
        output = model(x)

    return output.float()