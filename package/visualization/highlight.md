# Table of Contents

* [highlight](#highlight)
  * [highlighted\_images](#highlight.highlighted_images)
  * [highlighted\_image](#highlight.highlighted_image)

<a name="highlight"></a>
# highlight

<a name="highlight.highlighted_images"></a>
#### highlighted\_images

```python
highlighted_images(images: Union[np.ndarray, torch.Tensor], patch_classifications: Union[np.ndarray, torch.Tensor], color: Tuple[int, int, int] = (255, 0, 0)) -> np.ndarray
```

Highlights imageareas that contains anomalys on multiple images.

**Arguments**:

- `images` - The images to be drawn upon.
- `patch_classifications` - Anomaly classifcations about the images.
- `color` - The highlight color.
  

**Returns**:

- `h_images` - array of higlighted images.

<a name="highlight.highlighted_image"></a>
#### highlighted\_image

```python
highlighted_image(image: Union[np.ndarray, torch.Tensor], patch_classification: Union[np.ndarray, torch.Tensor], color: Tuple[int, int, int] = (255, 0, 0)) -> np.ndarray
```

Highlights imageareas that contains anomalys

**Arguments**:

- `image` - The image to be drawn upon.
- `patch_classification` - Anomaly classifcations about the image.
- `color` - The highlight color.
  

**Returns**:

- `h_image` - array of higlighted images.

