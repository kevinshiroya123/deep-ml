import torch


def cross_entropy(logits, targets):
    shifted = logits - logits.max(
        dim=1, keepdim=True
    ).values

    log_normalizer = torch.log(
        torch.exp(shifted).sum(dim=1)
    )

    correct_scores = shifted.gather(
        dim=1,
        index=targets.unsqueeze(1)
    ).squeeze(1)

    losses = log_normalizer - correct_scores

    return losses.mean()