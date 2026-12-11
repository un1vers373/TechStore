from django.core.management.base import BaseCommand
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Заполняет базу данных категориями и тестовыми товарами TechStore'

    def handle(self, *args, **kwargs):
        categories_data = [
            {
                'name': 'Видеокарты',
                'slug': 'videokarty',
                'description': 'Видеокарты NVIDIA GeForce RTX и AMD Radeon для 4K-гейминга, стриминга и работы с ИИ.',
                'image_url': 'https://images.unsplash.com/photo-1591488320449-011701bb6704?auto=format&fit=crop&w=900&q=80',
            },
            {
                'name': 'Процессоры',
                'slug': 'processory',
                'description': 'Многоядерные процессоры AMD Ryzen и Intel Core последних поколений.',
                'image_url': 'https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?auto=format&fit=crop&w=900&q=80',
            },
            {
                'name': 'Оперативная память',
                'slug': 'operativnaya-pamyat',
                'description': 'Высокочастотные комплекты DDR5 и DDR4 с RGB-подсветкой и низкими таймингами.',
                'image_url': 'https://images.unsplash.com/photo-1562976540-1502c2145186?auto=format&fit=crop&w=900&q=80',
            },
            {
                'name': 'Материнские платы',
                'slug': 'materinskie-platy',
                'description': 'Надёжные платы с мощными цепями питания VRM, PCIe 5.0 и Wi-Fi 7.',
                'image_url': 'https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=900&q=80',
            },
            {
                'name': 'SSD и HDD',
                'slug': 'ssd-i-hdd',
                'description': 'Сверхбыстрые NVMe M.2 Gen5 SSD и ёмкие жёсткие диски для хранения данных.',
                'image_url': 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?auto=format&fit=crop&w=900&q=80',
            },
            {
                'name': 'Блоки питания',
                'slug': 'bloki-pitaniya',
                'description': 'Модульные блоки питания ATX 3.1 с сертификатами 80 PLUS Gold и Platinum.',
                'image_url': 'https://images.unsplash.com/photo-1587202372616-b43abea06c2a?auto=format&fit=crop&w=900&q=80',
            },
            {
                'name': 'Корпуса для ПК',
                'slug': 'korpusa-dlya-pk',
                'description': 'Продуваемые корпуса формата Mid-Tower и Full-Tower с закалённым стеклом.',
                'image_url': 'https://images.unsplash.com/photo-1587202372775-e229f172b9d7?auto=format&fit=crop&w=900&q=80',
            },
            {
                'name': 'Системы охлаждения',
                'slug': 'sistemy-ohlazhdeniya',
                'description': 'Жидкостные СЖО 360 мм и башенные кулеры для максимального отвода тепла.',
                'image_url': 'https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?auto=format&fit=crop&w=900&q=80',
            },
        ]

        cat_objs = {}
        for item in categories_data:
            cat, _ = Category.objects.update_or_create(slug=item['slug'], defaults=item)
            cat_objs[item['slug']] = cat

        products_data = [
            {
                'category': cat_objs['videokarty'],
                'name': 'NVIDIA GeForce RTX 5090 Founders Edition',
                'slug': 'nvidia-geforce-rtx-5090-fe',
                'short_description': '32GB GDDR7, 512-bit, DLSS 4, флагман для 4K и AI',
                'description': 'Флагманская видеокарта на архитектуре Blackwell с 32 ГБ сверхбыстрой памяти GDDR7, поддержкой трассировки лучей нового поколения и DLSS 4.',
                'price': 1999.00,
                'image_url': 'https://images.unsplash.com/photo-1591488320449-011701bb6704?auto=format&fit=crop&w=900&q=80',
                'stock': 5,
                'is_popular': True,
            },
            {
                'category': cat_objs['videokarty'],
                'name': 'ASUS ROG Strix RTX 4080 Super OC',
                'slug': 'asus-rog-strix-rtx-4080-super',
                'short_description': '16GB GDDR6X, 3 вентилятора Axial-tech, подсветка Aura',
                'description': 'Премиальная система охлаждения, усиленная подсистема питания и высокий заводской разгон для игр в разрешении 4K.',
                'price': 1149.00,
                'image_url': 'https://images.unsplash.com/photo-1587202372634-32705e3bf49c?auto=format&fit=crop&w=900&q=80',
                'stock': 8,
                'is_popular': True,
            },
            {
                'category': cat_objs['processory'],
                'name': 'AMD Ryzen 9 9950X',
                'slug': 'amd-ryzen-9-9950x',
                'short_description': '16 ядер / 32 потока, до 5.7 ГГц, сокет AM5, Zen 5',
                'description': 'Топовый процессор архитектуры Zen 5 для рабочих станций, рендеринга и бескомпромиссного гейминга.',
                'price': 649.00,
                'image_url': 'https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?auto=format&fit=crop&w=900&q=80',
                'stock': 12,
                'is_popular': True,
            },
            {
                'category': cat_objs['processory'],
                'name': 'Intel Core i9-14900K',
                'slug': 'intel-core-i9-14900k',
                'short_description': '24 ядра (8P+16E), до 6.0 ГГц, LGA1700, DDR5',
                'description': 'Высокопроизводительный процессор с частотой до 6.0 ГГц из коробки и поддержкой PCIe 5.0.',
                'price': 549.00,
                'image_url': 'https://images.unsplash.com/photo-1555617981-dac3880eac6e?auto=format&fit=crop&w=900&q=80',
                'stock': 14,
                'is_popular': False,
            },
            {
                'category': cat_objs['operativnaya-pamyat'],
                'name': 'Corsair Dominator Titanium 64GB DDR5',
                'slug': 'corsair-dominator-titanium-64gb-ddr5',
                'short_description': '2x32GB, 6600 МГц, CL32, XMP 3.0, RGB',
                'description': 'Экстремальная оперативная память DDR5 со сменными верхними планками и индивидуально адресуемой RGB-подсветкой.',
                'price': 289.00,
                'image_url': 'https://images.unsplash.com/photo-1562976540-1502c2145186?auto=format&fit=crop&w=900&q=80',
                'stock': 20,
                'is_popular': True,
            },
            {
                'category': cat_objs['materinskie-platy'],
                'name': 'ASUS ROG Crosshair X870E Hero',
                'slug': 'asus-rog-crosshair-x870e-hero',
                'short_description': 'Socket AM5, DDR5, 5x M.2, Wi-Fi 7, USB4',
                'description': 'Флагманская материнская плата для AMD Ryzen 9000 с 18+2+2 фазами питания и поддержкой пяти накопителей M.2.',
                'price': 699.00,
                'image_url': 'https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=900&q=80',
                'stock': 7,
                'is_popular': False,
            },
            {
                'category': cat_objs['ssd-i-hdd'],
                'name': 'Samsung 990 PRO 2TB NVMe M.2',
                'slug': 'samsung-990-pro-2tb',
                'short_description': 'PCIe 4.0 x4, чтение до 7450 МБ/с, запись 6900 МБ/с',
                'description': 'Сверхбыстрый твердотельный накопитель с никелированным контроллером для мгновенной загрузки игр и проектов.',
                'price': 179.00,
                'image_url': 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?auto=format&fit=crop&w=900&q=80',
                'stock': 25,
                'is_popular': True,
            },
            {
                'category': cat_objs['bloki-pitaniya'],
                'name': 'Seasonic Vertex GX-1000 ATX 3.0',
                'slug': 'seasonic-vertex-gx-1000',
                'short_description': '1000 Вт, 80 PLUS Gold, кабель 12VHPWR, модульный',
                'description': 'Полностью модульный блок питания с японскими конденсаторами, гибридным режимом вентилятора и 10-летней гарантией.',
                'price': 219.00,
                'image_url': 'https://images.unsplash.com/photo-1587202372616-b43abea06c2a?auto=format&fit=crop&w=900&q=80',
                'stock': 15,
                'is_popular': False,
            },
            {
                'category': cat_objs['korpusa-dlya-pk'],
                'name': 'NZXT H9 Flow Black Mid-Tower',
                'slug': 'nzxt-h9-flow-black',
                'short_description': 'Двухкамерный корпус, панорамное стекло, 4 вентилятора',
                'description': 'Просторный корпус с перфорированной верхней панелью и великолепным обзором комплектующих с двух сторон.',
                'price': 169.00,
                'image_url': 'https://images.unsplash.com/photo-1587202372775-e229f172b9d7?auto=format&fit=crop&w=900&q=80',
                'stock': 11,
                'is_popular': True,
            },
            {
                'category': cat_objs['sistemy-ohlazhdeniya'],
                'name': 'Lian Li Galahad II Trinity 360',
                'slug': 'lian-li-galahad-ii-trinity-360',
                'short_description': 'СЖО 360 мм, помпа 3200 об/мин, ARGB-подсветка',
                'description': 'Эффективная система жидкостного охлаждения с медным водоблоком и тремя высокостатическими вентиляторами.',
                'price': 159.00,
                'image_url': 'https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?auto=format&fit=crop&w=900&q=80',
                'stock': 9,
                'is_popular': False,
            },
        ]

        for p_data in products_data:
            Product.objects.update_or_create(slug=p_data['slug'], defaults=p_data)

        self.stdout.write(self.style.SUCCESS('База данных TechStore успешно заполнена категориями и товарами!'))
