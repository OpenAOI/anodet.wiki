# Table of Contents

* [patch\_core](#patch_core)
  * [PatchCore](#patch_core.PatchCore)
    * [\_\_init\_\_](#patch_core.PatchCore.__init__)
    * [to\_device](#patch_core.PatchCore.to_device)
    * [fit](#patch_core.PatchCore.fit)
    * [predict](#patch_core.PatchCore.predict)
    * [evaluate](#patch_core.PatchCore.evaluate)

<a name="patch_core"></a>
# patch\_core

Provides classes and functions for working with PatchCore.

<a name="patch_core.PatchCore"></a>
## PatchCore Objects

```python
class PatchCore()
```

A PatchCore model with functions to train and perform inference.

<a name="patch_core.PatchCore.__init__"></a>
#### \_\_init\_\_

```python
 | __init__(backbone: str = 'resnet18', device: torch.device = torch.device('cpu'), embedding_coreset: Optional[torch.Tensor] = None, channel_indices: Optional[torch.Tensor] = None, layer_indices: Optional[List[int]] = None, layer_hook: Optional[Callable[[torch.Tensor], torch.Tensor]] = None) -> None
```

Construct the model and initialize the attributes

**Arguments**:

- `backbone` - The name of the desired backbone. Must be one of: [resnet18, wide_resnet50].
- `device` - The device where to run the model.
- `embedding_coreset` - A tensor with the coreset, with size (N, D), \
  where N is the number of vectors and D is the number of channel_indices.
- `channel_indices` - A tensor with the desired channel indices to extract \
  from the backbone, with size (D).
- `layer_indices` - A list with the desired layers to extract from the backbone, \
  allowed indices are 1, 2, 3 and 4.
- `layer_hook` - A function that can modify the layers during extraction.

<a name="patch_core.PatchCore.to_device"></a>
#### to\_device

```python
 | to_device(device: torch.device) -> None
```

Perform device conversion on backone, mean, cov_inv and channel_indices

**Arguments**:

- `device` - The device where to run the model.

<a name="patch_core.PatchCore.fit"></a>
#### fit

```python
 | fit(dataloader: torch.utils.data.DataLoader, sampling_ratio: float = 0.001) -> None
```

Fit the model (i.e. embedding_coreset) to data.

**Arguments**:

- `dataloader` - A pytorch dataloader, with sample dimensions (B, D, H, W), \
  containing normal images.

<a name="patch_core.PatchCore.predict"></a>
#### predict

```python
 | predict(batch: torch.Tensor, n_neighbors: int = 9, nn_algorithm: str = "ball_tree", nn_metric: str = "minkowski", apply_gaussian: bool = True, apply_resize: bool = True) -> Tuple[torch.Tensor, torch.Tensor]
```

Make a prediction on test images.

**Arguments**:

- `batch` - A batch of test images, with dimension (B, D, h, w).
- `n_neighbors` - See documentation of sklearn.neighbors.NearestNeighbors.
- `nn_metric` - See documentation of sklearn.neighbors.NearestNeighbors.
- `nn_metric` - See documentation of sklearn.neighbors.NearestNeighbors.
- `apply_gaussian` - If true apply gaussian blur on score map.
- `apply_resize` - If true resize the score_map to size of images in batch.
  

**Returns**:

- `image_scores` - A tensor with the image level scores, with dimension (B).
- `score_map` - A tensor with the patch level scores, with dimension (B, H, W)

<a name="patch_core.PatchCore.evaluate"></a>
#### evaluate

```python
 | evaluate(dataloader: torch.utils.data.DataLoader, n_neighbors: int = 9, nn_algorithm: str = "ball_tree", nn_metric: str = "minkowski", apply_gaussian: bool = True, apply_resize: bool = True)
```

Run predict on all images in a dataloader and return the results.

**Arguments**:

- `dataloader` - A pytorch dataloader, with sample dimensions (B, D, H, W), \
  containing normal images.
- `n_neighbors` - See documentation of sklearn.neighbors.NearestNeighbors.
- `nn_metric` - See documentation of sklearn.neighbors.NearestNeighbors.
- `nn_metric` - See documentation of sklearn.neighbors.NearestNeighbors.
- `apply_gaussian` - If true apply gaussian blur on score map.
- `apply_resize` - If true resize the score_map to size of images in batch.
  

**Returns**:

- `images` - An array containing all input images.
- `image_classifications_target` - An array containing the target \
  classifications on image level.
- `masks_target` - An array containing the target classifications on patch level.
- `image_scores` - An array containing the predicted scores on image level.
- `score_maps` - An array containing the predicted scores on patch level.

