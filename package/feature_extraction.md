# Table of Contents

* [feature\_extraction](#feature_extraction)
  * [ResnetEmbeddingsExtractor](#feature_extraction.ResnetEmbeddingsExtractor)
    * [\_\_init\_\_](#feature_extraction.ResnetEmbeddingsExtractor.__init__)
    * [to\_device](#feature_extraction.ResnetEmbeddingsExtractor.to_device)
    * [forward](#feature_extraction.ResnetEmbeddingsExtractor.forward)
    * [from\_dataloader](#feature_extraction.ResnetEmbeddingsExtractor.from_dataloader)
  * [concatenate\_layers](#feature_extraction.concatenate_layers)
  * [concatenate\_two\_layers](#feature_extraction.concatenate_two_layers)

<a name="feature_extraction"></a>
# feature\_extraction

Provides classes and functions for extracting embedding vectors from neural networks.

<a name="feature_extraction.ResnetEmbeddingsExtractor"></a>
## ResnetEmbeddingsExtractor Objects

```python
class ResnetEmbeddingsExtractor(torch.nn.Module)
```

A class to hold, and extract embedding vectors from, a resnet.

**Attributes**:

- `backbone` - The resnet from which to extract embedding vectors.

<a name="feature_extraction.ResnetEmbeddingsExtractor.__init__"></a>
#### \_\_init\_\_

```python
 | __init__(backbone_name: str, device: torch.device) -> None
```

Construct the backbone and set appropriate mode and device

**Arguments**:

- `backbone_name` - The name of the desired backbone. Must be
  one of: [resnet18, wide_resnet50].
- `device` - The device where to run the network.

<a name="feature_extraction.ResnetEmbeddingsExtractor.to_device"></a>
#### to\_device

```python
 | to_device(device: torch.device) -> None
```

Perform device conversion on backone

See pytorch docs for documentation on torch.Tensor.to

<a name="feature_extraction.ResnetEmbeddingsExtractor.forward"></a>
#### forward

```python
 | forward(batch: torch.Tensor, channel_indices: Optional[torch.Tensor] = None, layer_hook: Optional[Callable[[torch.Tensor], torch.Tensor]] = None, layer_indices: Optional[List[int]] = None) -> torch.Tensor
```

Run inference on backbone and return the embedding vectors.

**Arguments**:

- `batch` - A batch of images.
- `channel_indices` - A list of indices with the desired channels to include in
  the embedding vectors.
- `layer_hook` - A function that runs on each layer of the resnet before
  concatenating them.
- `layer_indices` - A list of indices with the desired layers to include in the
  embedding vectors.
  

**Returns**:

- `embedding_vectors` - The embedding vectors.

<a name="feature_extraction.ResnetEmbeddingsExtractor.from_dataloader"></a>
#### from\_dataloader

```python
 | from_dataloader(dataloader: DataLoader, channel_indices: Optional[torch.Tensor] = None, layer_hook: Optional[Callable[[torch.Tensor], torch.Tensor]] = None, layer_indices: Optional[List[int]] = None) -> torch.Tensor
```

Same as self.forward but take a dataloader instead of a tensor as argument.

<a name="feature_extraction.concatenate_layers"></a>
#### concatenate\_layers

```python
concatenate_layers(layers: List[torch.Tensor]) -> torch.Tensor
```

Scale all tensors to the heigth and width of the first tensor and concatenate them.

<a name="feature_extraction.concatenate_two_layers"></a>
#### concatenate\_two\_layers

```python
concatenate_two_layers(layer1: torch.Tensor, layer2: torch.Tensor) -> torch.Tensor
```

Scale the second tensor to the height and width of the first tensor and concatenate them.

