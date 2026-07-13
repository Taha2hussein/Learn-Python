{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "b6561dea-42a1-4ace-bec9-765b1ac75c47",
   "metadata": {},
   "outputs": [],
   "source": [
    "# install numpy Library \n",
    "\n",
    "import numpy as num"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2a5588fc-a8e6-4add-af75-4bb52c9e1aa3",
   "metadata": {},
   "outputs": [],
   "source": [
    "# practice numbpy methods "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "a90dc95a-29f4-4632-ae89-6705ee579c2e",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.float64(-0.26237485370392877)"
      ]
     },
     "execution_count": 2,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "numpy.sin(50)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "0f24164e-1b22-40c1-b47e-e1c518300c65",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.float64(0.15425144988758405)"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "num.cos(30)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "dbc4f6fb-8e34-4ac3-b5e3-0a804f83951f",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.float64(40.0)"
      ]
     },
     "execution_count": 6,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "num.round(40.4)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 40,
   "id": "f186ccec-eb79-4ce2-8211-e2bba04d4019",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[101  51   9  88  47  26  87  98  24  44]\n"
     ]
    }
   ],
   "source": [
    "number = num.random.randint(104,size=10)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 46,
   "id": "03d58b98-77b0-433a-9df1-5b7ef1dcda2f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[0.70746904 0.31573176 0.55521815 0.49518838 0.37584996]\n"
     ]
    }
   ],
   "source": [
    "number = num.random.random(size=5)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 51,
   "id": "5a766e4e-dd20-47af-b7ab-a5c1ab78563b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[[0.94746275 0.98363772 0.80119302]\n",
      "  [0.57754983 0.13336543 0.00520248]]]\n"
     ]
    }
   ],
   "source": [
    "number = num.random.rand(2,3)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 94,
   "id": "f39ae77b-4131-4cbb-906b-bcea66b06b5c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "4\n"
     ]
    }
   ],
   "source": [
    "number = num.random.randint(1,5)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 79,
   "id": "b31e63b8-f1df-44f1-9f35-5be2f4957f3b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[[0.92815547 0.77469151 0.00287595]\n",
      "  [0.75968359 0.13856404 0.53425211]\n",
      "  [0.12493216 0.89705947 0.05513323]]]\n"
     ]
    }
   ],
   "source": [
    "number = num.random.rand(1,3,3)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 80,
   "id": "72846292-1da9-4d7f-9f7a-380d368afba6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[[ 5  1 15  7]\n",
      "  [ 7 16 13 10]\n",
      "  [ 5 17 10  4]]\n",
      "\n",
      " [[ 6  9  4  3]\n",
      "  [ 5 15  6 11]\n",
      "  [ 6 18  9 13]]]\n"
     ]
    }
   ],
   "source": [
    "number = num.random.randint(1,20,(2,3,4))\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 81,
   "id": "dc0c5fa1-55c0-456c-960f-2642d95ace9b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "13.0\n"
     ]
    }
   ],
   "source": [
    "print(num.ceil(12.1))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 82,
   "id": "ff0d0960-75a7-4d84-9caf-e0d1fba55a51",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "12.0\n"
     ]
    }
   ],
   "source": [
    "print(num.floor(12.7))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 83,
   "id": "7ffde6fd-dd4a-49fa-9f9d-9fed06739f6a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "13.0\n"
     ]
    }
   ],
   "source": [
    "print(num.round(12.7))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 84,
   "id": "c087239a-578f-42e3-80f3-fc2b01dff17a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([[ 1, 26, 18, 23,  8],\n",
       "       [26, 12, 25,  3,  3],\n",
       "       [22,  9, 22, 18,  1],\n",
       "       [10, 10, 24, 14,  6],\n",
       "       [11,  4, 20, 29, 19]])"
      ]
     },
     "execution_count": 84,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "number = num.random.randint(1,30,(5,5))\n",
    "number"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 76,
   "id": "7f4fae16-4575-4be1-bbb5-18302acce125",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "[4, 6, 1, 7, 3, 5, 2]"
      ]
     },
     "execution_count": 76,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "list = [1,2,3,4,5,6,7]\n",
    "num.random.shuffle(list)\n",
    "list"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 97,
   "id": "996b3bc7-45f9-45b7-8316-414acf466f6c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "25\n"
     ]
    }
   ],
   "source": [
    "number = num.power(5,2)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 99,
   "id": "7e34b69d-fa11-48ca-bd6f-b1c61b089c2c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0\n"
     ]
    }
   ],
   "source": [
    "number = num.mod(5,5)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 100,
   "id": "fa6620c9-dd3a-4600-8854-8be7bc9c4538",
   "metadata": {},
   "outputs": [],
   "source": [
    "## if i have matrix and i wnant to loop it and excute condition and if true do something else do another something"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 109,
   "id": "301a54e6-a9c1-4ea0-b4e2-98df9ee88e10",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[48 38 40]\n",
      " [41  9 30]\n",
      " [47 47 39]\n",
      " [38 33 30]]\n",
      "[['38' '28' '30']\n",
      " ['31' 'test' '20']\n",
      " ['37' '37' '29']\n",
      " ['28' '23' '20']]\n"
     ]
    }
   ],
   "source": [
    "number = num.random.randint(1,50,(4,3))\n",
    "print(number)\n",
    "print('----------------')\n",
    "number2 = num.where(number>20,number-10,f'test')\n",
    "print(number2)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 115,
   "id": "8fcc1ccc-1070-440f-bb92-2c9fa0331ad9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[ 0  1  2  3  4  5  6  7  8  9 10 11]\n",
      " [12 13 14 15 16 17 18 19 20 21 22 23]\n",
      " [24 25 26 27 28 29 30 31 32 33 34 35]]\n"
     ]
    }
   ],
   "source": [
    "number = num.arange(36).reshape(3,12)\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 116,
   "id": "9659dd43-bbe1-4e32-83c3-39097a270c69",
   "metadata": {},
   "outputs": [],
   "source": [
    "## Arrays"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 180,
   "id": "daf3d8f0-9108-4df9-a582-1a89de110268",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[1 4 2 1 8 4]\n",
      "----------------\n",
      "6\n",
      "----------------\n",
      "{np.int64(8), np.int64(1), np.int64(2), np.int64(4)}\n",
      "----------------\n",
      "2\n",
      "----------------\n",
      "[[1 4]\n",
      " [2 1]\n",
      " [8 4]]\n",
      "----------------\n",
      "[ 0  1  2  3  4  5  6  7  8  9 10 11]\n",
      "----------------\n",
      "['this digit is even', 'this digit is odd', 'this digit is even', 'this digit is odd', 'this digit is even', 'this digit is odd', 'this digit is even', 'this digit is odd', 'this digit is even', 'this digit is odd', 'this digit is even', 'this digit is odd']\n"
     ]
    }
   ],
   "source": [
    "numbers = num.array([1,4,2,1,8,4])\n",
    "print(numbers)\n",
    "print('----------------')\n",
    "print(len(numbers))\n",
    "print('----------------')\n",
    "uniquesNumber = set(numbers)\n",
    "print(uniquesNumber)\n",
    "print('----------------')\n",
    "print(numbers[2])\n",
    "print('----------------')\n",
    "numbers = numbers.reshape(3,2)\n",
    "print(numbers)\n",
    "print('----------------')\n",
    "ranges = num.array(range(12))\n",
    "print(ranges)\n",
    "print('----------------')\n",
    "number = ['this digit is even' if num.mod(digit,2) == 0 else 'this digit is odd' for digit in ranges]\n",
    "print(number)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 140,
   "id": "26b23a7c-96de-4b7d-bb2f-6a65d215adb0",
   "metadata": {},
   "outputs": [],
   "source": [
    "## count each number in list"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 185,
   "id": "3443be3f-2249-4bdc-a4ff-c6dea2203f18",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[1 4 2 1 8 4 5 3 2 2 2]\n",
      "----------------\n",
      "1\n",
      "----------------\n",
      "\n",
      "4\n",
      "\n",
      "\n",
      "8\n",
      "4\n",
      "5\n",
      "3\n",
      "\n",
      "\n",
      "\n"
     ]
    }
   ],
   "source": [
    "numbers = num.array([1,4,2,1,8,4,5,3,2,2,2])\n",
    "print(numbers)\n",
    "print('----------------')\n",
    "dict = {}\n",
    "for item in numbers:\n",
    "    dict[item] = dict.get(item,0)+1\n",
    "dict\n",
    "dict[4]\n",
    "greaterThanTwo = num.count_nonzero('$$' in 's$$$dfsdf')\n",
    "print((greaterThanTwo))\n",
    "print('----------------')\n",
    "number = [print(digit) if digit > 2 else print('') for digit in numbers]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 187,
   "id": "ed69bce8-ec88-498f-b192-f88fe17e31bc",
   "metadata": {},
   "outputs": [],
   "source": [
    "#Numpy Arrays Operations"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 195,
   "id": "d65c1fef-acdd-4d69-8e32-79a90d73c055",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[ 3  5  7]\n",
      " [ 6  8 10]\n",
      " [ 9 11 13]]\n"
     ]
    }
   ],
   "source": [
    "array1 = num.array([[1,2,3],[4,5,6],[7,8,9]])\n",
    "array2 = num.array([2,3,4])\n",
    "addition = array1+array2\n",
    "print(addition)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 203,
   "id": "256a6ba1-558d-4cba-b182-736c2728b907",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[0 1 2]\n",
      " [3 4 5]]\n",
      "[2 3 4]\n",
      "[[ 0  3  8]\n",
      " [ 6 12 20]]\n"
     ]
    }
   ],
   "source": [
    "array1 = num.array(range(6)).reshape(2,3)\n",
    "array2 = num.array([2,3,4])\n",
    "print(array1)\n",
    "print(array2)\n",
    "print(array1*array2)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 204,
   "id": "a1f1cf5e-1c00-4697-89ba-1fe98af8d185",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "45\n"
     ]
    }
   ],
   "source": [
    "array1 = num.array([[1,2,3],[4,5,6],[7,8,9]])\n",
    "print(num.sum(array1))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 209,
   "id": "1f9a30b0-0ee4-4ffa-8c9b-c711762c7140",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[np.int64(6), np.int64(15), np.int64(24)]\n"
     ]
    }
   ],
   "source": [
    "array1 = num.array([[1,2,3],[4,5,6],[7,8,9]])\n",
    "sub = [num.sum(item) for item in array1]\n",
    "print(sub)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 210,
   "id": "587a4750-9f35-4cf6-8d0d-eac407b4dc2e",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Date"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 211,
   "id": "59786d8e-bddf-4b1b-ad78-b88541b18be9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "9 days\n"
     ]
    }
   ],
   "source": [
    "order_Date = num.datetime64('2024-06-01')\n",
    "delivered_Date = num.datetime64('2024-06-10')\n",
    "print(delivered_Date - order_Date)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2d7849fa-63a2-480a-9b81-b581ea9ac95d",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
