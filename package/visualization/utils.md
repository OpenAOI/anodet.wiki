# Table of Contents

* [utils](#utils)
  * [merge\_images](#utils.merge_images)
  * [frame\_image](#utils.frame_image)
  * [blend\_image](#utils.blend_image)
  * [composite\_image](#utils.composite_image)
  * [normalize\_patch\_scores](#utils.normalize_patch_scores)
  * [normalize\_matrix](#utils.normalize_matrix)
  * [to\_numpy](#utils.to_numpy)

<a name="utils"></a>
# utils

<a name="utils.merge_images"></a>
#### merge\_images

```python
merge_images(images: Union[np.ndarray, torch.Tensor], margin: int = 0) -> np.ndarray
```

Combine multiple images to a big image, with a specified margin,
between the images.

**Arguments**:

- `images` - The images to merge
- `margin` - Margin between the images
  

**Returns**:

- `tot_image` - The merged image

<a name="utils.frame_image"></a>
#### frame\_image

```python
frame_image(image: Union[np.ndarray, torch.Tensor], padding: int = 30, color: Tuple[int, int, int] = (0, 0, 0)) -> np.ndarray
```

Draws a colored frame around a image.

**Arguments**:

- `image` - The image to put frame around.
- `padding` - The thickness of the frame.
- `color` - The color of the frame.
  

**Returns**:

- `f_image` - The framed image.

<a name="utils.blend_image"></a>
#### blend\_image

```python
blend_image(image_one: Union[np.ndarray, torch.Tensor], image_two: Union[np.ndarray, torch.Tensor], alpha: float = 0.5) -> np.ndarray
```

Draws image on another image, with a set opacity.

**Arguments**:

- `image_one` - The base image.
- `image_two` - The image to draw with.
- `alpha` - The opacity of image two.
  

**Returns**:

- `blended_image` - The blended image.

<a name="utils.composite_image"></a>
#### composite\_image

```python
composite_image(image_one: Union[np.ndarray, torch.Tensor], image_two: Union[np.ndarray, torch.Tensor], mask: Union[np.ndarray, torch.Tensor]) -> np.ndarray
```

Draws image_two over image_one using a mask,
Areas marked a
s 1 is transparent and 0 draws image_two with
opacity 1.

**Arguments**:

- `image_one` - The base image.
- `image_two` - The image to draw with.
- `mask` - mask on where to draw the image.
  

**Returns**:

- `tot_Image` - The combined image.

<a name="utils.normalize_patch_scores"></a>
#### normalize\_patch\_scores

```python
normalize_patch_scores(patch_scores: Union[np.ndarray, torch.Tensor], min_v: Optional[float] = None, max_v: Optional[float] = None) -> np.ndarray
```

Takes a set of patch_scores and normalize them to values between 0-1.

**Arguments**:

  max_v:
  min_v:
- `patch_scores` - array of patch_scores.
  

**Returns**:

- `normalized_matrix` - A normalized numpy array.

<a name="utils.normalize_matrix"></a>
#### normalize\_matrix

```python
normalize_matrix(matrix: np.ndarray, minimum: float, maximum: float) -> np.ndarray
```

**Arguments**:

- `matrix` - Matrix to be normalized.
- `minimum` - minimum value to use in normalization.
- `maximum` - maximum value to use in normalization.
  

**Returns**:

  normalized matrix

<a name="utils.to_numpy"></a>
#### to\_numpy

```python
to_numpy(in_array: Union[np.ndarray, torch.Tensor]) -> np.ndarray
```

Casts a tensor to a numpy array

**Arguments**:

- `in_array` - The array to be casted
  

**Returns**:

- `np_array` - a casted numpy array

