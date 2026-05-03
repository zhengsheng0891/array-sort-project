"""
Array Sorting API

简单的排序 API 服务，支持数组排序功能。
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

# ===== 核心排序算法 =====

def bubble_sort(arr):
    """
    冒泡排序算法
    
    Args:
        arr: 待排序数组
    
    Returns:
        None (原地排序)
    """
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def binary_search(arr, target):
    """
    二分查找算法
    
    Args:
        arr: 已排序的数组
        target: 目标值
    
    Returns:
        int: 目标值在数组中的索引，如果不存在返回 -1
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


# ===== FastAPI 应用 =====

app = FastAPI(
    title="Array Sorting API",
    description="提供数组排序和查找功能的 API 服务",
    version="1.0.0"
)

# 启用 CORS，允许前端跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ===== 数据模型 =====

class SortRequest(BaseModel):
    """排序请求数据模型"""
    array: List[int]


class SearchRequest(BaseModel):
    """查找请求数据模型"""
    array: List[int]
    target: int


# ===== API 端点 =====

@app.get("/")
def read_root():
    """健康检查"""
    return {
        "message": "Array Sorting API is running",
        "docs": "访问 /docs 查看完整 API 文档"
    }


@app.post("/api/sort")
def sort_array(request: SortRequest):
    """
    排序数组
    
    Args:
        request: 包含待排序数组的请求
    
    Returns:
        dict: 排序后的数组和状态信息
    """
    try:
        if not request.array:
            return {"error": "数组不能为空", "status": "error"}
        
        if len(request.array) > 10000:
            return {"error": "数组大小不能超过 10000", "status": "error"}
        
        arr = request.array.copy()
        bubble_sort(arr)
        
        return {
            "sorted": arr,
            "status": "success",
            "size": len(arr)
        }
    
    except Exception as e:
        return {"error": str(e), "status": "error"}


@app.post("/api/search")
def search_array(request: SearchRequest):
    """
    在已排序的数组中查找元素
    
    Args:
        request: 包含数组和目标值的请求
    
    Returns:
        dict: 目标值的索引和状态信息
    """
    try:
        if not request.array:
            return {"error": "数组不能为空", "status": "error"}
        
        # 先排序，再查找
        arr = request.array.copy()
        bubble_sort(arr)
        
        index = binary_search(arr, request.target)
        
        return {
            "target": request.target,
            "index": index,
            "found": index != -1,
            "status": "success"
        }
    
    except Exception as e:
        return {"error": str(e), "status": "error"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
