def accumulated_step(model, micro_batches, optimizer, criterion):
    optimizer.zero_grad()

    num_batches = len(micro_batches)
    total_loss = 0.0

    for x, y in micro_batches:
        predictions = model(x)
        loss = criterion(predictions, y)

        total_loss += loss.item()
        (loss / num_batches).backward()

    optimizer.step()

    return total_loss / num_batches