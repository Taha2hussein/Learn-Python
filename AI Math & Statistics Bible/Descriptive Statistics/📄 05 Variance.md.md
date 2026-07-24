---
aliases:
  - Variance
tags:
  - statistics
---

---

# Variance

## الفكرة

تقيس مدى تشتت البيانات حول المتوسط.

---

## متى أفكر فيها؟

إذا أردت معرفة هل البيانات متقاربة أم متباعدة.

---

## المعادلة

Var(X)=Σ(x−μ)² / n

---

## شرح الرموز

Var

التباين

μ

المتوسط

x

القيمة

---

## لماذا نربع؟

لأن الموجب والسالب سيلغي كل منهما الآخر.

التربيع يجعل جميع القيم موجبة.

---

## مثال

Mean = 10

القيم

8

10

12

↓

Variance = 2.67

---

## الاستخدامات

- Statistics
- PCA
- Feature Scaling
- Machine Learning

---

## المميزات

تقيس التشتت بدقة.

---

## العيوب

الوحدة تصبح مربعة.

---

## Python

```python
np.var(x)

df.var()
```

---

## Common Mistakes

نسيان طرح المتوسط أولًا.

---

## Interview Notes

كلما زادت Variance زاد انتشار البيانات.

---

## AI Usage

PCA

Feature Selection

Normalization

Standardization

---

## Real World Examples

- تذبذب الأسهم
- اختلاف درجات الطلاب
- اختلاف أسعار المنازل

---

# 🧠 Knowledge Graph

## Previous

[[Mean]]

[[Range]]

---

## Next

[[Standard Deviation]]

---

## Used In

[[Z Score]]

[[Normal Distribution]]

[[Sharpe Ratio]]

[[Machine Learning]]

---

## Related Concepts

[[Standard Deviation]]

[[IQR]]