#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Page Generator for UAE Car Services Website
Generates hundreds of pages with different keywords and locations
"""

import os
import json

# Emirates and their major cities/areas
emirates_data = {
    "dubai": {
        "name": "دبي",
        "areas": [
            "مارينا دبي", "دبي مول", "الخليج التجاري", "جميرا", "الديرة", "بر دبي",
            "شارع الشيخ زايد", "داون تاون", "دبي هيلز", "جبل علي", "دبي لاند",
            "سيليكون أوازيس", "دبي مارينا", "نخلة جميرا", "ديسكفري جاردنز",
            "موتور سيتي", "أرابيان رانشيز", "دبي ساوث", "المرقبات", "الصفوح",
            "أم سقيم", "الخليج", "القرهود", "الكرامة", "المنخول", "الراس"
        ]
    },
    "abudhabi": {
        "name": "أبوظبي",
        "areas": [
            "كورنيش أبوظبي", "مارينا أبوظبي", "جزيرة ياس", "الخالدية", "المنطقة التجارية",
            "العين", "الوثبة", "خليفة سيتي", "شارع النيل", "الزعفرانة", "الريم",
            "شاطئ الراحة", "جزيرة السعديات", "مطار أبوظبي", "مصفح", "المشرف",
            "البطين", "الكابيتال", "الفلاح", "الظفرة", "ليوا", "مدينة زايد"
        ]
    },
    "sharjah": {
        "name": "الشارقة",
        "areas": [
            "وسط الشارقة", "المجاز", "الراشدية", "الغوير", "السبخة", "الرقة",
            "خورفكان", "الذيد", "صحراء الشارقة", "مطار الشارقة", "المنطقة الصناعية",
            "القاسمية", "النهدة", "الطوار", "حلوان", "عجمان الحدود", "دبا",
            "كلباء", "الحمرية", "الممزر", "ضاحية الإمارات", "الفلج", "مليحة"
        ]
    },
    "ajman": {
        "name": "عجمان",
        "areas": [
            "وسط عجمان", "الروضة", "النعيمية", "الراشدية", "الأصايل", "منطقة كورنيش عجمان",
            "مطار عجمان", "المنطقة الحرة", "الجرف", "الحليو", "المصفوت", "مصفوت",
            "الطلاع", "الزورا", "المنامة", "الياسمين", "العوضة", "البستان"
        ]
    },
    "rak": {
        "name": "رأس الخيمة",
        "areas": [
            "وسط رأس الخيمة", "الحمرا", "العقة", "خزام", "الجزيرة الحمراء", "الضيت",
            "شمل", "مسافي", "ذراع", "المعيريض", "الخران", "الجموم", "الغيل",
            "دقداقة", "منطقة الخوض", "الحلة", "المعمورة", "صقر", "الطويين"
        ]
    },
    "fujairah": {
        "name": "الفجيرة",
        "areas": [
            "وسط الفجيرة", "الحيل", "القرية", "مسافي", "البديعة", "ضبا", "الطويين",
            "كلباء", "أقة", "الغيل", "الطيبة", "الغويفات", "مردوف", "مضب",
            "وادي حام", "البثنة", "الشوكة", "وادي سيجي", "القوز", "ميدان"
        ]
    },
    "umm_al_quwain": {
        "name": "أم القيوين",
        "areas": [
            "وسط أم القيوين", "السلامة", "الراشدية", "فلج المعلا", "أم القيوين الجديدة",
            "المدار", "السنية", "المنطقة الحرة", "أحمد بن راشد", "الدرية",
            "الخوض", "الحمراء", "البور", "الجزيرة", "اليسيرة"
        ]
    }
}

# Services in Arabic
services = [
    "ونش", "صيانة السيارات", "تأجير السيارات", "خدمات الطوارئ", "إصلاح الإطارات",
    "توصيل الوقود", "خدمات المفاتيح", "فحص السيارات", "تنظيف السيارات",
    "خدمات الزيوت", "خدمات البطارية", "إنقاذ السيارات", "نقل السيارات",
    "ورشة السيارات", "قطع الغيار", "تأمين السيارات", "رخصة القيادة",
    "فحص شامل", "خدمات الديكور", "تلميع السيارات"
]

# Service types
service_types = ["شقق", "فلل", "مكاتب", "محلات تجارية", "مستودعات", "أراضي"]

def create_html_page(emirate_key, emirate_name, area, service, page_type="area"):
    """Create an HTML page for a specific emirate, area and service"""
    
    # Generate SEO-friendly filename
    filename = f"{emirate_key}-{area.replace(' ', '-').replace('أ', 'a').replace('ب', 'b').replace('ت', 't').replace('د', 'd').replace('ر', 'r').replace('ز', 'z').replace('س', 's').replace('ش', 'sh').replace('ع', 'a').replace('ف', 'f').replace('ق', 'q').replace('ك', 'k').replace('ل', 'l').replace('م', 'm').replace('ن', 'n').replace('ه', 'h').replace('و', 'w').replace('ي', 'y')}-{service.replace(' ', '-')}.html"
    
    # Create the HTML content
    html_content = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{service} {area} | {emirate_name} | 0588410700</title>
    <meta name="description" content="{service} في {area}, {emirate_name}. خدمات متميزة على مدار 24 ساعة. اتصل الآن 0588410700 للحصول على أفضل الخدمات">
    <meta name="keywords" content="{service} {area}, {service} {emirate_name}, خدمات السيارات {area}, {service} الإمارات, 0588410700">
    <link rel="stylesheet" href="../styles.css">
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>
    <!-- Header -->
    <header class="header">
        <nav class="navbar">
            <div class="container">
                <div class="nav-brand">
                    <h1><a href="../index.html" style="color:white;text-decoration:none;">خدمات السيارات الإمارات</a></h1>
                </div>
                <ul class="nav-menu">
                    <li><a href="../index.html">الرئيسية</a></li>
                    <li><a href="../emirates/{emirate_key}.html">{emirate_name}</a></li>
                    <li><a href="#services">خدماتنا</a></li>
                    <li><a href="#contact">اتصل بنا</a></li>
                </ul>
                <div class="contact-info">
                    <a href="tel:0588410700" class="phone-btn">
                        <i class="fas fa-phone"></i> 0588410700
                    </a>
                    <a href="https://wa.me/971588410700" class="whatsapp-btn" target="_blank">
                        <i class="fab fa-whatsapp"></i> واتساب
                    </a>
                </div>
            </div>
        </nav>
    </header>

    <!-- Hero Section -->
    <section class="hero">
        <div class="container">
            <div class="hero-content">
                <h1>{service} في {area}, {emirate_name}</h1>
                <p>نقدم أفضل خدمات {service} في {area} على مدار 24 ساعة بجودة عالية وأسعار مناسبة</p>
                <div class="hero-buttons">
                    <a href="tel:0588410700" class="btn btn-primary">اتصل الآن: 0588410700</a>
                    <a href="https://wa.me/971588410700" class="btn btn-secondary">واتساب</a>
                </div>
            </div>
        </div>
    </section>

    <!-- Services Section -->
    <section id="services" class="services">
        <div class="container">
            <h2>خدمات {service} في {area}</h2>
            <div class="services-grid">
                <div class="service-card">
                    <i class="fas fa-tools"></i>
                    <h3>{service} {area} 24 ساعة</h3>
                    <p>نقدم خدمات {service} المتخصصة في {area}, {emirate_name} على مدار الساعة</p>
                    <ul style="text-align:right; margin:1rem 0;">
                        <li>{service} سريع في {area}</li>
                        <li>خدمات طوارئ {area}</li>
                        <li>فريق متخصص محلي</li>
                        <li>أسعار مناسبة في {emirate_name}</li>
                    </ul>
                </div>
                <div class="service-card">
                    <i class="fas fa-phone"></i>
                    <h3>خدمة العملاء</h3>
                    <p>فريق خدمة العملاء متاح لخدمتكم في {area}</p>
                    <ul style="text-align:right; margin:1rem 0;">
                        <li>رد فوري على الاستفسارات</li>
                        <li>متابعة مستمرة</li>
                        <li>استشارات مجانية</li>
                        <li>خدمة باللغة العربية</li>
                    </ul>
                </div>
                <div class="service-card">
                    <i class="fas fa-map-marker-alt"></i>
                    <h3>تغطية المنطقة</h3>
                    <p>نغطي جميع أحياء {area} في {emirate_name}</p>
                    <ul style="text-align:right; margin:1rem 0;">
                        <li>وصول سريع لجميع المناطق</li>
                        <li>معرفة ممتازة بالطرق</li>
                        <li>خدمة في جميع الأوقات</li>
                        <li>تغطية شاملة</li>
                    </ul>
                </div>
                <div class="service-card">
                    <i class="fas fa-star"></i>
                    <h3>جودة متميزة</h3>
                    <p>نضمن جودة عالية في جميع خدماتنا</p>
                    <ul style="text-align:right; margin:1rem 0;">
                        <li>فنيون مؤهلون</li>
                        <li>معدات حديثة</li>
                        <li>ضمان على الخدمة</li>
                        <li>رضا العملاء أولويتنا</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <!-- Article Section -->
    <section class="article-section" style="padding:80px 0; background:white;">
        <div class="container">
            <h2>دليل {service} في {area}, {emirate_name}</h2>
            <div class="article-content" style="max-width:800px; margin:0 auto; line-height:1.8;">
                <h3>لماذا تختار خدماتنا في {area}؟</h3>
                <p>يعتبر {area} من أهم المناطق في {emirate_name}، ونحن نفخر بتقديم أفضل خدمات {service} في هذه المنطقة الحيوية. فريقنا المتخصص يضمن حصولكم على خدمة عالية الجودة تلبي احتياجاتكم.</p>
                
                <h3>خدمات {service} الشاملة</h3>
                <p>نقدم مجموعة واسعة من خدمات {service} في {area}:</p>
                <ul style="margin:1rem 0;">
                    <li>خدمات {service} طوال أيام الأسبوع</li>
                    <li>استجابة سريعة للطوارئ</li>
                    <li>فريق متخصص ومدرب</li>
                    <li>معدات وأدوات حديثة</li>
                    <li>أسعار تنافسية ومناسبة</li>
                </ul>
                
                <h3>مميزات المنطقة</h3>
                <p>{area} منطقة مميزة في {emirate_name} تتميز بـ:</p>
                <ul style="margin:1rem 0;">
                    <li>موقع استراتيجي ممتاز</li>
                    <li>بنية تحتية متطورة</li>
                    <li>سهولة الوصول والمواصلات</li>
                    <li>تنوع الخدمات المتاحة</li>
                </ul>
                
                <h3>كيفية الحصول على خدماتنا</h3>
                <p>للحصول على خدمات {service} في {area}:</p>
                <ol style="margin:1rem 0;">
                    <li>اتصل بنا على الرقم 0588410700</li>
                    <li>حدد نوع الخدمة المطلوبة</li>
                    <li>أخبرنا بموقعك في {area}</li>
                    <li>احصل على عرض سعر مجاني</li>
                    <li>احجز موعداً مناسباً</li>
                </ol>
                
                <h3>اتصل بنا الآن</h3>
                <p>لا تتردد في الاتصال بنا للحصول على أفضل خدمات {service} في {area}, {emirate_name}. نحن متاحون على مدار 24 ساعة على الرقم <strong>0588410700</strong> أو عبر واتساب.</p>
            </div>
        </div>
    </section>

    <!-- Contact Section -->
    <section id="contact" class="contact">
        <div class="container">
            <h2>اتصل بنا في {area}</h2>
            <div class="contact-content">
                <div class="contact-info">
                    <div class="contact-item">
                        <i class="fas fa-phone"></i>
                        <div>
                            <h3>هاتف {area}</h3>
                            <p><a href="tel:0588410700">0588410700</a></p>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fab fa-whatsapp"></i>
                        <div>
                            <h3>واتساب {area}</h3>
                            <p><a href="https://wa.me/971588410700">0588410700</a></p>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fas fa-map-marker-alt"></i>
                        <div>
                            <h3>المنطقة</h3>
                            <p>{area}, {emirate_name}</p>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fas fa-clock"></i>
                        <div>
                            <h3>ساعات العمل</h3>
                            <p>24 ساعة، 7 أيام في الأسبوع</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-bottom">
                <p>&copy; 2024 {service} {area} - خدمات السيارات. جميع الحقوق محفوظة.</p>
                <div class="footer-keywords">
                    <p>{service} {area} | {service} {emirate_name} | خدمات السيارات {area} | 0588410700</p>
                </div>
            </div>
        </div>
    </footer>

    <!-- WhatsApp Floating Button -->
    <div class="whatsapp-float">
        <a href="https://wa.me/971588410700" target="_blank">
            <i class="fab fa-whatsapp"></i>
        </a>
    </div>

    <!-- Call Button -->
    <div class="call-float">
        <a href="tel:0588410700">
            <i class="fas fa-phone"></i>
        </a>
    </div>

    <script src="../script.js"></script>
</body>
</html>"""
    
    return html_content, filename

def generate_sitemap(pages):
    """Generate XML sitemap for all pages"""
    sitemap_content = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>https://www.carservices-uae.com/</loc>
        <lastmod>2024-01-01</lastmod>
        <changefreq>daily</changefreq>
        <priority>1.0</priority>
    </url>
'''
    
    for page in pages:
        sitemap_content += f'''    <url>
        <loc>https://www.carservices-uae.com/{page}</loc>
        <lastmod>2024-01-01</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.8</priority>
    </url>
'''
    
    sitemap_content += '</urlset>'
    return sitemap_content

def main():
    """Main function to generate all pages"""
    base_path = "c:/Users/HP/80000"
    areas_path = os.path.join(base_path, "areas")
    
    # Create areas directory if it doesn't exist
    os.makedirs(areas_path, exist_ok=True)
    
    generated_pages = []
    page_count = 0
    
    print("Generating pages for UAE Car Services...")
    
    # Generate pages for each emirate, area and service combination
    for emirate_key, emirate_data in emirates_data.items():
        emirate_name = emirate_data["name"]
        areas = emirate_data["areas"]
        
        print(f"Generating pages for {emirate_name}...")
        
        for area in areas:
            for service in services:
                # Generate main service page
                html_content, filename = create_html_page(emirate_key, emirate_name, area, service)
                
                # Save the file
                file_path = os.path.join(areas_path, filename)
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                generated_pages.append(f"areas/{filename}")
                page_count += 1
                
                # Print progress every 100 pages
                if page_count % 100 == 0:
                    print(f"Generated {page_count} pages...")
    
    # Generate sitemap
    sitemap_content = generate_sitemap(generated_pages)
    sitemap_path = os.path.join(base_path, "sitemap.xml")
    with open(sitemap_path, 'w', encoding='utf-8') as f:
        f.write(sitemap_content)
    
    print(f"✅ Successfully generated {page_count} pages!")
    print(f"✅ Generated sitemap.xml with {len(generated_pages)} URLs")
    print(f"✅ All files saved in {areas_path}")

if __name__ == "__main__":
    main()