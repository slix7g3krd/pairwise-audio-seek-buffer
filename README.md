# pairwise-audio-seek-buffer

## 领域

应用开发

## 主题

音频拖动进度与缓冲

## 说明

拖动按预览分离、寻址按请求代次、播放按单一音源。

## 目录

- `mobile/__init__.py`
- `mobile/audioseek.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_audioseek.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
