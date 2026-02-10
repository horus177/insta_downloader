// 1. وظيفة إظهار اللودر عند إرسال الرابط
function showLoader() {
    const loader = document.getElementById('loading');
    if (loader) {
        loader.style.display = 'block';
    }
}

// 2. تفعيل اللودر عند الضغط على زر التحميل في الصفحة الرئيسية
const mainForm = document.querySelector('form');
if (mainForm) {
    mainForm.onsubmit = function() {
        showLoader();
    };
}

// 3. ميزة نسخ الرابط (اختياري لو أضفت زر نسخ في صفحة التحميل)
function copyDownloadLink(link) {
    navigator.clipboard.writeText(link).then(() => {
        alert("تم نسخ رابط التحميل بنجاح!");
    });
}

// 4. تأثير حركي لزر التحميل النهائي في صفحة download.html
const downloadBtn = document.querySelector('.btn-download');
if (downloadBtn) {
    downloadBtn.addEventListener('click', function() {
        // نغير النص والأيقونة لحظة الضغط
        this.innerHTML = '<i class="fa-solid fa-hourglass-start"></i> جاري فتح التحميل...';
        
        // يعود الشكل الأصلي بعد 3 ثوانٍ
        setTimeout(() => {
            this.innerHTML = '<i class="fa-solid fa-download"></i> اضغط للتحميل الآن';
        }, 3000);
    });
}