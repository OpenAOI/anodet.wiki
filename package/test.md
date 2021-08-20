# Table of Contents

* [test](#test)
  * [visualize\_eval\_data](#test.visualize_eval_data)
  * [visualize\_eval\_pair](#test.visualize_eval_pair)
  * [optimal\_threshold](#test.optimal_threshold)

<a name="test"></a>
# test

Provides functions for testing trained models on images and whole datasets.

<a name="test.visualize_eval_data"></a>
#### visualize\_eval\_data

```python
visualize_eval_data(image_classifications_target: np.ndarray, masks_target: np.ndarray, image_scores: np.ndarray, score_maps: np.ndarray) -> None
```

Visualize image and pixel level results from eval_data.

<a name="test.visualize_eval_pair"></a>
#### visualize\_eval\_pair

```python
visualize_eval_pair(target: np.ndarray, prediction: np.ndarray) -> None
```

Visualize results of binary prediction.

<a name="test.optimal_threshold"></a>
#### optimal\_threshold

```python
optimal_threshold(target: np.ndarray, prediction: np.ndarray) -> Tuple[Any, Any, Any]
```

Calculate optimal threshold for binary prediction.

