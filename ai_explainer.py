def generate_explanation(result):

    message = "تم تحليل عملية التحويل.\n\n"

    if result["risk_level"] == "مرتفع":
        message += "🚨 رصد تيقّن عدة مؤشرات تدل على ارتفاع احتمالية الاحتيال.\n\n"

    elif result["risk_level"] == "متوسط":
        message += "⚠️ توجد بعض مؤشرات المخاطرة التي تستدعي التحقق.\n\n"

    else:
        message += "✅ لم يتم رصد مؤشرات احتيال واضحة.\n\n"

    message += "الأسباب:\n"

    for reason in result["reasons"]:
        message += f"• {reason}\n"

    message += f"\nالتوصية:\n{result['recommendation']}"

    return message