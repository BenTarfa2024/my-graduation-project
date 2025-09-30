# مشروع التخرج: توقع الطلب على الطاقة

هذا المشروع يستخدم تقنيات التعلم الآلي لتوقع الطلب على الطاقة استنادًا إلى بيانات تاريخية.

## المميزات
- تحليل البيانات (EDA) مع التصورات.
- مقارنة بين عدة نماذج (Linear Regression, XGBoost).
- API للحصول على التنبؤات.
- حاوية Docker جاهزة للتشغيل.

## طريقة التشغيل
```bash
git clone https://github.com/username/energy-forecast-project.git
cd energy-forecast-project
pip install -r requirements.txt
python src/train.py
python src/api.py
```

## طريقة التشغيل عبر Docker
```bash
docker build -t energy-forecast .
docker run -p 5000:5000 energy-forecast
```

## اختبار API
```bash
curl -X POST http://127.0.0.1:5000/predict -H "Content-Type: application/json" -d '{"temperature": 25, "population": 2000}'
```
