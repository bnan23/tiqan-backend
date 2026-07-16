from fraud_database import reported_accounts


def calculate_risk(data):

    score = 0
    reasons = []

    # هل المستفيد جديد؟
    if not data.transferred_before:
        score += 30
        reasons.append("أول تحويل لهذا المستفيد.")

    # مصدر العملية
    if data.source == "وسائل التواصل الاجتماعي":
        score += 35
        reasons.append("تم التعرف على المستفيد عبر وسائل التواصل الاجتماعي.")

    # مبلغ كبير
    if data.amount > 5000:
        score += 20
        reasons.append("قيمة التحويل مرتفعة.")

    # التحقق من الحساب في قاعدة البلاغات
    if data.iban in reported_accounts:

        account = reported_accounts[data.iban]
        reports = account["reports"]
        fraud_type = account["fraud_type"]

        if reports > 0:
            score += reports * 2
            reasons.append(
                f"تم العثور على {reports} بلاغًا سابقًا مرتبطًا بهذا الحساب ({fraud_type})."
            )

    # سبب التحويل
    if "آيفون" in data.reason or "iPhone" in data.reason:
        score += 15
        reasons.append("شراء منتج مرتفع القيمة من شخص غير معروف.")

    # تحديد مستوى الخطورة
    if score >= 70:
        level = "مرتفع"
        recommendation = "ننصح بعدم إتمام التحويل."

    elif score >= 40:
        level = "متوسط"
        recommendation = "تحقق من هوية المستفيد قبل المتابعة."

    else:
        level = "منخفض"
        recommendation = "لا توجد مؤشرات واضحة على الاحتيال."

    # الحد الأعلى للدرجة
    score = min(score, 100)

    return {
        "risk_score": score,
        "risk_level": level,
        "recommendation": recommendation,
        "reasons": reasons
    }