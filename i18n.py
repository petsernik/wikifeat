import re
from enum import Enum

from constants import CMD_LANG, CMD_STATUS, CMD_RANDOM, CMD_LIMIT, CMD_ABOUT, CMD_GET, CMD_CANCEL, CMD_RENDERTEXT


class TKey(str, Enum):
    TRY_AGAIN_THIS_PAGE = 'try_again_this_page'
    READ_ARTICLE = 'read_article'
    TEXT_LICENSE = 'text_license'
    TEXT_ALL_PAGES_LICENSE = 'text_all_pages_license'

    IMAGE_LICENSE_SINGLE = 'image_license_single'
    IMAGE_LICENSE_MULTIPLE = 'image_license_multiple'

    AUTHOR_SINGLE = 'author_single'
    AUTHOR_MULTIPLE = 'author_multiple'
    AUTHOR_UNKNOWN = 'author_unknown'

    SOURCE_SINGLE = 'source_single'
    SOURCE_MULTIPLE = 'source_multiple'

    FAIR_USE = 'fair_use'
    PUBLIC_DOMAIN = 'public_domain'

    FONTS_AUTHOR = 'fonts_author'

    ARTICLE_NOT_CHANGED = 'article_not_changed'
    NEW_ARTICLE_SELECTED = 'new_article_selected'

    MAIN_PAGE = 'main_page'
    TODAY_TEMPLATE = 'TODAY_TEMPLATE'
    RANDOM_FEATURED_PAGE = 'random_featured_page'

    # UX
    ABOUT = 'start_commands'
    SPAM_BLOCK = 'spam_block'
    LIMIT_REMAINING = 'limit_remaining'
    LIMIT_EXCEEDED = 'limit_exceeded'
    NEED_SUBSCRIPTION = 'need_subscription'
    STATUS_OK = 'status_ok'
    LANG_CHANGED = 'lang_changed'
    AVAILABLE_LANGS = 'available_langs'
    GET_PROMPT = 'download_prompt'
    GET_ERROR = 'download_error'
    RENDERTEXT_PROMPT = 'rendertext_prompt'
    RENDERTEXT_TOO_LONG = 'rendertext_too_long'
    CANCEL_OK = 'cancel_ok'
    DISAMBIG_END = 'disambig_end'

    # Reading mode
    READ_ARTICLE_HERE = 'read_article_here'
    BACK_TO_ARTICLE = 'back_to_article'

    UNEXPECTED_ERROR = 'unexpected_error'

    PROCESSING_REQUEST = 'processing_request'
    PROCESSING_ERROR = 'processing_error'

    WIKIMEDIA_COMMONS_TITLE = 'wikimedia_commons_title'
    NAZI_REJECT_TEXT = 'nazi_reject_text'


# ISO 639-1
TRANSLATIONS = {
    'ru': {
        TKey.READ_ARTICLE: 'Читать статью',
        TKey.TEXT_LICENSE: 'Лицензия на текст: CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Лицензия на текст, представленный на этой и последующих страницах: CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Лицензия на изображение: {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Лицензии на изображение: {licenses}',

        TKey.AUTHOR_SINGLE: 'автор: {author}',
        TKey.AUTHOR_MULTIPLE: 'автор(ы): {author}',
        TKey.AUTHOR_UNKNOWN: 'автор неизвестен',

        TKey.SOURCE_SINGLE: 'источник: {source}',
        TKey.SOURCE_MULTIPLE: 'источник(и): {source}',

        TKey.FAIR_USE: 'Добросовестное использование',
        TKey.PUBLIC_DOMAIN: 'Общественное достояние',

        TKey.FONTS_AUTHOR: 'автор шрифта: {author}',

        TKey.ARTICLE_NOT_CHANGED: 'Избранная статья не изменилась',
        TKey.NEW_ARTICLE_SELECTED: 'Избрана новая статья: {title}',

        TKey.READ_ARTICLE_HERE: 'Читать статью здесь',
        TKey.BACK_TO_ARTICLE: 'Назад к статье',
    },

    'en': {
        TKey.READ_ARTICLE: 'Read article',
        TKey.TEXT_LICENSE: 'Text license: CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Text license for this and subsequent pages: CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Image license: {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Image licenses: {licenses}',

        TKey.AUTHOR_SINGLE: 'author: {author}',
        TKey.AUTHOR_MULTIPLE: 'author(s): {author}',
        TKey.AUTHOR_UNKNOWN: 'author unknown',

        TKey.SOURCE_SINGLE: 'source: {source}',
        TKey.SOURCE_MULTIPLE: 'source(s): {source}',

        TKey.FAIR_USE: 'Fair use',
        TKey.PUBLIC_DOMAIN: 'Public domain',

        TKey.FONTS_AUTHOR: 'font author: {author}',

        TKey.ARTICLE_NOT_CHANGED: 'Featured article has not changed',
        TKey.NEW_ARTICLE_SELECTED: 'New featured article selected: {title}',

        TKey.READ_ARTICLE_HERE: 'Read article here',
        TKey.BACK_TO_ARTICLE: 'Back to article',
    },

    'fr': {
        TKey.READ_ARTICLE: 'Lire l’article',
        TKey.TEXT_LICENSE: 'Licence du texte : CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Licence du texte sur cette page et les suivantes : CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Licence de l’image : {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Licences des images : {licenses}',

        TKey.AUTHOR_SINGLE: 'auteur : {author}',
        TKey.AUTHOR_MULTIPLE: 'auteurs : {author}',
        TKey.AUTHOR_UNKNOWN: 'auteur inconnu',

        TKey.SOURCE_SINGLE: 'source : {source}',
        TKey.SOURCE_MULTIPLE: 'sources : {source}',

        TKey.FAIR_USE: 'Usage équitable',
        TKey.PUBLIC_DOMAIN: 'Domaine public',

        TKey.FONTS_AUTHOR: 'auteur de la police : {author}',

        TKey.ARTICLE_NOT_CHANGED: "L'article vedette n'a pas changé",
        TKey.NEW_ARTICLE_SELECTED: 'Nouvel article vedette sélectionné : {title}',

        TKey.READ_ARTICLE_HERE: 'Lire l’article ici',
        TKey.BACK_TO_ARTICLE: 'Retour à l’article',
    },

    'de': {
        TKey.READ_ARTICLE: 'Artikel lesen',
        TKey.TEXT_LICENSE: 'Textlizenz: CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Textlizenz für diese und folgende Seiten: CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Bildlizenz: {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Bildlizenzen: {licenses}',

        TKey.AUTHOR_SINGLE: 'Autor: {author}',
        TKey.AUTHOR_MULTIPLE: 'Autoren: {author}',
        TKey.AUTHOR_UNKNOWN: 'Autor unbekannt',

        TKey.SOURCE_SINGLE: 'Quelle: {source}',
        TKey.SOURCE_MULTIPLE: 'Quellen: {source}',

        TKey.FAIR_USE: 'Fair Use',
        TKey.PUBLIC_DOMAIN: 'Gemeinfrei',

        TKey.FONTS_AUTHOR: 'Schriftautor: {author}',

        TKey.ARTICLE_NOT_CHANGED: 'Ausgewählter Artikel hat sich nicht geändert',
        TKey.NEW_ARTICLE_SELECTED: 'Neuer ausgewählter Artikel: {title}',

        TKey.READ_ARTICLE_HERE: 'Artikel hier lesen',
        TKey.BACK_TO_ARTICLE: 'Zurück zum Artikel',
    },

    'es': {
        TKey.READ_ARTICLE: 'Leer artículo',
        TKey.TEXT_LICENSE: 'Licencia del texto: CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Licencia del texto de esta y las siguientes páginas: CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Licencia de imagen: {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Licencias de imagen: {licenses}',

        TKey.AUTHOR_SINGLE: 'autor: {author}',
        TKey.AUTHOR_MULTIPLE: 'autores: {author}',
        TKey.AUTHOR_UNKNOWN: 'autor desconocido',

        TKey.SOURCE_SINGLE: 'fuente: {source}',
        TKey.SOURCE_MULTIPLE: 'fuentes: {source}',

        TKey.FAIR_USE: 'Uso legítimo',
        TKey.PUBLIC_DOMAIN: 'Dominio público',

        TKey.FONTS_AUTHOR: 'autor de la fuente: {author}',

        TKey.ARTICLE_NOT_CHANGED: 'El artículo destacado no ha cambiado',
        TKey.NEW_ARTICLE_SELECTED: 'Nuevo artículo destacado seleccionado: {title}',

        TKey.READ_ARTICLE_HERE: 'Leer artículo aquí',
        TKey.BACK_TO_ARTICLE: 'Volver al artículo',
    },

    'it': {
        TKey.READ_ARTICLE: 'Leggi articolo',
        TKey.TEXT_LICENSE: 'Licenza del testo: CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Licenza del testo di questa e delle pagine successive: CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Licenza immagine: {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Licenze immagini: {licenses}',

        TKey.AUTHOR_SINGLE: 'autore: {author}',
        TKey.AUTHOR_MULTIPLE: 'autori: {author}',
        TKey.AUTHOR_UNKNOWN: 'autore sconosciuto',

        TKey.SOURCE_SINGLE: 'fonte: {source}',
        TKey.SOURCE_MULTIPLE: 'fonti: {source}',

        TKey.FAIR_USE: 'Uso corretto',
        TKey.PUBLIC_DOMAIN: 'Dominio pubblico',

        TKey.FONTS_AUTHOR: 'autore del font: {author}',

        TKey.ARTICLE_NOT_CHANGED: 'L’articolo in evidenza non è cambiato',
        TKey.NEW_ARTICLE_SELECTED: 'Nuovo articolo in evidenza selezionato: {title}',

        TKey.READ_ARTICLE_HERE: 'Leggi articolo qui',
        TKey.BACK_TO_ARTICLE: 'Torna all’articolo',
    },

    'pt': {
        TKey.READ_ARTICLE: 'Ler artigo',
        TKey.TEXT_LICENSE: 'Licença do texto: CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Licença do texto desta e das páginas seguintes: CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Licença da imagem: {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Licenças das imagens: {licenses}',

        TKey.AUTHOR_SINGLE: 'autor: {author}',
        TKey.AUTHOR_MULTIPLE: 'autores: {author}',
        TKey.AUTHOR_UNKNOWN: 'autor desconhecido',

        TKey.SOURCE_SINGLE: 'fonte: {source}',
        TKey.SOURCE_MULTIPLE: 'fontes: {source}',

        TKey.FAIR_USE: 'Conteúdo restrito',
        TKey.PUBLIC_DOMAIN: 'Domínio público',

        TKey.FONTS_AUTHOR: 'autor da fonte: {author}',

        TKey.ARTICLE_NOT_CHANGED: 'O artigo em destaque não mudou',
        TKey.NEW_ARTICLE_SELECTED: 'Novo artigo em destaque selecionado: {title}',

        TKey.READ_ARTICLE_HERE: 'Ler artigo aqui',
        TKey.BACK_TO_ARTICLE: 'Voltar ao artigo',
    },

    'pl': {
        TKey.READ_ARTICLE: 'Czytaj artykuł',
        TKey.TEXT_LICENSE: 'Licencja tekstu: CC BY-SA',
        TKey.TEXT_ALL_PAGES_LICENSE: 'Licencja tekstu na tej i kolejnych stronach: CC BY-SA',

        TKey.IMAGE_LICENSE_SINGLE: 'Licencja obrazu: {license}',
        TKey.IMAGE_LICENSE_MULTIPLE: 'Licencje obrazów: {licenses}',

        TKey.AUTHOR_SINGLE: 'autor: {author}',
        TKey.AUTHOR_MULTIPLE: 'autorzy: {author}',
        TKey.AUTHOR_UNKNOWN: 'autor nieznany',

        TKey.SOURCE_SINGLE: 'źródło: {source}',
        TKey.SOURCE_MULTIPLE: 'źródła: {source}',

        TKey.FAIR_USE: 'Dozwolony użytek',
        TKey.PUBLIC_DOMAIN: 'Domena publiczna',

        TKey.FONTS_AUTHOR: 'autor czcionki: {author}',

        TKey.ARTICLE_NOT_CHANGED: 'Wyróżniony artykuł nie zmienił się',
        TKey.NEW_ARTICLE_SELECTED: 'Wybrano nowy wyróżniony artykuł: {title}',

        TKey.READ_ARTICLE_HERE: 'Czytaj artykuł tutaj',
        TKey.BACK_TO_ARTICLE: 'Powrót do artykułu',
    },
}

# Categories from https://www.wikidata.org/wiki/Q4387444, THANKS :)
ADDITIONAL_TRANSLATIONS = {
    'ru': {
        TKey.MAIN_PAGE: 'Заглавная страница',
        TKey.TODAY_TEMPLATE: 'Шаблон:Текущая избранная статья',
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Категория:Википедия:Избранные_статьи_по_алфавиту',
    },
    'en': {
        TKey.MAIN_PAGE: 'Main Page',
        TKey.TODAY_TEMPLATE: "Wikipedia:Today's featured article",
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Category:Featured articles',
    },
    'fr': {
        TKey.MAIN_PAGE: 'Wikipédia:Accueil principal',
        TKey.TODAY_TEMPLATE: '',
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Catégorie:Article de qualité',
    },
    'de': {
        TKey.MAIN_PAGE: 'Wikipedia:Hauptseite',
        TKey.TODAY_TEMPLATE: '',
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Kategorie:Wikipedia:Exzellent',
    },
    'es': {
        TKey.MAIN_PAGE: 'Wikipedia:Portada',
        TKey.TODAY_TEMPLATE: '',
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Categoría:Wikipedia:Artículos destacados',
    },
    'it': {
        TKey.MAIN_PAGE: 'Pagina principale',
        TKey.TODAY_TEMPLATE: '',
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Categoria:Voci_in_vetrina_su_it.wiki',
    },
    'pt': {
        TKey.MAIN_PAGE: 'Wikipédia:Página_principal',
        TKey.TODAY_TEMPLATE: '',
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Categoria:!Artigos destacados',
    },
    'pl': {
        TKey.MAIN_PAGE: 'Wikipedia:Strona główna',
        TKey.TODAY_TEMPLATE: '',
        TKey.RANDOM_FEATURED_PAGE: 'Special:RandomInCategory/Kategoria:Artykuły na Medal',
    },
}

for lang, data in ADDITIONAL_TRANSLATIONS.items():
    TRANSLATIONS.setdefault(lang, {}).update(data)

RU_USER_COMMANDS = (
    f"/{CMD_STATUS} — проверить статус\n"
    f"/{CMD_RANDOM} — получить случайную избранную статью\n"
    f"/{CMD_GET} — получить статью по ссылке или заголовку\n"
    f"/{CMD_RENDERTEXT} — получить картинку с текстом\n"
    f"/{CMD_CANCEL} — отменить действие\n"
    f"/{CMD_LIMIT} — посмотреть оставшийся дневной лимит (обновляется ежедневно в 00:00 по UTC времени)\n"
    f"/{CMD_LANG} — выбрать язык (choose language)\n"
    f"/{CMD_ABOUT} — о боте"
)


BOT_TRANSLATIONS = {
    'ru': {
        TKey.ABOUT: (
            f"Доступные команды:\n"
            f"{RU_USER_COMMANDS}\n"
            f"Также можно просто отправлять текст, тогда бот пришлёт в ответ статью (то же поведение будет и после вызова /{CMD_GET}), отправлять можно название статьи или же саму ссылку на статью"
        ),
        TKey.SPAM_BLOCK: 'Слишком частые запросы.',
        TKey.LIMIT_REMAINING: 'Осталось запросов: {count}',
        TKey.LIMIT_EXCEEDED: 'Суточный лимит исчерпан.',
        TKey.NEED_SUBSCRIPTION: 'Для доступа нужно подписаться на @wikifeat.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Язык изменён: {value}',
        TKey.AVAILABLE_LANGS: 'Доступные языки: {values}',
        TKey.GET_PROMPT: 'Отправьте точное название статьи (регистр важен) или ссылку на неё.',
        TKey.GET_ERROR: 'Не удалось найти или получить статью.',
        TKey.RENDERTEXT_PROMPT: 'Отправьте фразу для картинки.',
        TKey.RENDERTEXT_TOO_LONG: 'Фраза не помещается на картинке. Отправьте текст покороче.',
        TKey.CANCEL_OK: 'Действие отменено.',
        TKey.DISAMBIG_END: 'Больше вариантов нет.',
    },

    'en': {
        TKey.ABOUT: (
            f"Available commands:\n"
            f"/{CMD_STATUS} — check status\n"
            f"/{CMD_RANDOM} — get random featured article\n"
            f"/{CMD_GET} — get article by link or title\n"
            f"/{CMD_RENDERTEXT} — turn text into an image\n"
            f"/{CMD_CANCEL} — cancel action\n"
            f"/{CMD_LIMIT} — check remaining daily limit (resets daily at 00:00 UTC)\n"
            f"/{CMD_LANG} — choose language\n"
            f"/{CMD_ABOUT} — about\n"
            f"You can also just send text — the bot will reply with an article (same behavior as after /{CMD_GET}). You can send either the article title or a link."
        ),
        TKey.SPAM_BLOCK: 'Too many requests.',
        TKey.LIMIT_REMAINING: 'Requests remaining: {count}',
        TKey.LIMIT_EXCEEDED: 'Daily limit exceeded.',
        TKey.NEED_SUBSCRIPTION: 'You need to subscribe to @wikifeat.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Language changed: {value}',
        TKey.AVAILABLE_LANGS: 'Available languages: {values}',
        TKey.GET_PROMPT: 'Send exact article title (case-sensitive) or a link.',
        TKey.GET_ERROR: 'Failed to find or get the article.',
        TKey.RENDERTEXT_PROMPT: 'Send the text you want on the image.',
        TKey.RENDERTEXT_TOO_LONG: 'The text does not fit. Send a shorter phrase.',
        TKey.CANCEL_OK: 'Action cancelled.',
        TKey.DISAMBIG_END: 'No more options.',
    },

    'de': {
        TKey.ABOUT: (
            f"Verfügbare Befehle:\n"
            f"/{CMD_STATUS} — Status prüfen\n"
            f"/{CMD_RANDOM} — zufälligen hervorgehobenen Artikel erhalten\n"
            f"/{CMD_GET} — Artikel per Link oder Titel erhalten\n"
            f"/{CMD_RENDERTEXT} — Text als Bild erstellen\n"
            f"/{CMD_CANCEL} — abbrechen\n"
            f"/{CMD_LIMIT} — verbleibendes Tageslimit prüfen (wird täglich um 00:00 UTC zurückgesetzt)\n"
            f"/{CMD_LANG} — Sprache wählen (choose language)\n"
            f"/{CMD_ABOUT} — über den Bot\n"
            f"Sie können auch einfach Text senden — der Bot antwortet mit einem Artikel (gleiches Verhalten wie nach /{CMD_GET}). Sie können entweder den Artikeltitel oder einen Link senden."
        ),
        TKey.SPAM_BLOCK: 'Zu viele Anfragen.',
        TKey.LIMIT_REMAINING: 'Verbleibende Anfragen: {count}',
        TKey.LIMIT_EXCEEDED: 'Tageslimit erreicht.',
        TKey.NEED_SUBSCRIPTION: 'Abonniere @wikifeat für Zugriff.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Sprache geändert: {value}',
        TKey.AVAILABLE_LANGS: 'Verfügbare Sprachen: {values}',
        TKey.GET_PROMPT: 'Exakten Artikelnamen (Groß-/Kleinschreibung beachten) oder Link senden.',
        TKey.GET_ERROR: 'Artikel konnte nicht gefunden oder erhalten werden.',
        TKey.RENDERTEXT_PROMPT: 'Sende den Text, der auf dem Bild stehen soll.',
        TKey.RENDERTEXT_TOO_LONG: 'Der Text passt nicht ins Bild. Sende einen kürzeren Text.',
        TKey.CANCEL_OK: 'Aktion abgebrochen.',
        TKey.DISAMBIG_END: 'Keine weiteren Optionen.',
    },

    'fr': {
        TKey.ABOUT: (
            f"Commandes disponibles:\n"
            f"/{CMD_STATUS} — vérifier le statut\n"
            f"/{CMD_RANDOM} — article en vedette aléatoire\n"
            f"/{CMD_GET} — obtenir un article par lien ou titre\n"
            f"/{CMD_RENDERTEXT} — créer une image avec du texte\n"
            f"/{CMD_CANCEL} — annuler\n"
            f"/{CMD_LIMIT} — limite quotidienne restante (réinitialisée chaque jour à 00:00 UTC)\n"
            f"/{CMD_LANG} — choisir la langue (choose language)\n"
            f"/{CMD_ABOUT} — à propos\n"
            f"Vous pouvez aussi simplement envoyer du texte — le bot répondra avec un article (même comportement qu’après /{CMD_GET}). Vous pouvez envoyer le titre ou un lien."
        ),
        TKey.SPAM_BLOCK: 'Trop de requêtes.',
        TKey.LIMIT_REMAINING: 'Requêtes restantes : {count}',
        TKey.LIMIT_EXCEEDED: 'Limite quotidienne atteinte.',
        TKey.NEED_SUBSCRIPTION: 'Abonnez-vous à @wikifeat.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Langue changée : {value}',
        TKey.AVAILABLE_LANGS: 'Langues disponibles: {values}',
        TKey.GET_PROMPT: 'Envoyez le titre exact de l’article ou un lien.',
        TKey.GET_ERROR: 'Impossible de trouver ou d’obtenir l’article.',
        TKey.RENDERTEXT_PROMPT: 'Envoyez le texte à afficher sur l’image.',
        TKey.RENDERTEXT_TOO_LONG: 'Le texte ne tient pas sur l’image. Envoyez une phrase plus courte.',
        TKey.CANCEL_OK: 'Action annulée.',
        TKey.DISAMBIG_END: 'Plus d\'options disponibles.',
    },

    'es': {
        TKey.ABOUT: (
            f"Comandos disponibles:\n"
            f"/{CMD_STATUS} — comprobar estado\n"
            f"/{CMD_RANDOM} — artículo destacado aleatorio\n"
            f"/{CMD_GET} — obtener artículo por enlace o título\n"
            f"/{CMD_RENDERTEXT} — convertir texto en una imagen\n"
            f"/{CMD_CANCEL} — cancelar\n"
            f"/{CMD_LIMIT} — límite diario restante (se reinicia cada día a las 00:00 UTC)\n"
            f"/{CMD_LANG} — elegir idioma (choose language)\n"
            f"/{CMD_ABOUT} — acerca del bot\n"
            f"También puedes enviar texto directamente — el bot responderá con un artículo (mismo comportamiento que después de /{CMD_GET}). Puedes enviar el título o un enlace."
        ),
        TKey.SPAM_BLOCK: 'Demasiadas solicitudes.',
        TKey.LIMIT_REMAINING: 'Solicitudes restantes: {count}',
        TKey.LIMIT_EXCEEDED: 'Límite diario alcanzado.',
        TKey.NEED_SUBSCRIPTION: 'Suscríbete a @wikifeat.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Idioma cambiado: {value}',
        TKey.AVAILABLE_LANGS: 'Idiomas disponibles: {values}',
        TKey.GET_PROMPT: 'Envía el título exacto del artículo o un enlace.',
        TKey.GET_ERROR: 'No se pudo encontrar u obtener el artículo.',
        TKey.RENDERTEXT_PROMPT: 'Envía el texto que quieres mostrar en la imagen.',
        TKey.RENDERTEXT_TOO_LONG: 'El texto no cabe en la imagen. Envía una frase más corta.',
        TKey.CANCEL_OK: 'Acción cancelada.',
        TKey.DISAMBIG_END: 'No hay más opciones.',
    },

    'it': {
        TKey.ABOUT: (
            f"Comandi disponibili:\n"
            f"/{CMD_STATUS} — controlla stato\n"
            f"/{CMD_RANDOM} — articolo in evidenza casuale\n"
            f"/{CMD_GET} — ottenere articolo tramite link o titolo\n"
            f"/{CMD_RENDERTEXT} — creare un’immagine con del testo\n"
            f"/{CMD_CANCEL} — annulla\n"
            f"/{CMD_LIMIT} — limite giornaliero rimanente (si resetta ogni giorno alle 00:00 UTC)\n"
            f"/{CMD_LANG} — scegli lingua (choose language)\n"
            f"/{CMD_ABOUT} — informazioni\n"
            f"Puoi anche inviare semplicemente del testo — il bot risponderà con un articolo (stesso comportamento dopo /{CMD_GET}). Puoi inviare il titolo o un link."
        ),
        TKey.SPAM_BLOCK: 'Troppe richieste.',
        TKey.LIMIT_REMAINING: 'Richieste rimanenti: {count}',
        TKey.LIMIT_EXCEEDED: 'Limite giornaliero raggiunto.',
        TKey.NEED_SUBSCRIPTION: 'Iscriviti a @wikifeat.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Lingua cambiata: {value}',
        TKey.AVAILABLE_LANGS: 'Lingue disponibili: {values}',
        TKey.GET_PROMPT: 'Invia il titolo esatto dell’articolo o un link.',
        TKey.GET_ERROR: 'Impossibile trovare o ottenere l’articolo.',
        TKey.RENDERTEXT_PROMPT: 'Invia il testo da mostrare nell’immagine.',
        TKey.RENDERTEXT_TOO_LONG: 'Il testo non entra nell’immagine. Invia una frase più breve.',
        TKey.CANCEL_OK: 'Azione annullata.',
        TKey.DISAMBIG_END: 'Nessuna altra opzione.',
    },

    'pt': {
        TKey.ABOUT: (
            f"Comandos disponíveis:\n"
            f"/{CMD_STATUS} — verificar status\n"
            f"/{CMD_RANDOM} — artigo em destaque aleatório\n"
            f"/{CMD_GET} — obter artigo por link ou título\n"
            f"/{CMD_RENDERTEXT} — transformar texto em imagem\n"
            f"/{CMD_CANCEL} — cancelar\n"
            f"/{CMD_LIMIT} — limite diário restante (reinicia todos os dias às 00:00 UTC)\n"
            f"/{CMD_LANG} — escolher idioma (choose language)\n"
            f"/{CMD_ABOUT} — sobre o bot\n"
            f"Você também pode enviar texto diretamente — o bot responderá com um artigo (mesmo comportamento após /{CMD_GET}). Você pode enviar o título ou um link."
        ),
        TKey.SPAM_BLOCK: 'Muitas solicitações.',
        TKey.LIMIT_REMAINING: 'Solicitações restantes: {count}',
        TKey.LIMIT_EXCEEDED: 'Limite diário atingido.',
        TKey.NEED_SUBSCRIPTION: 'Inscreva-se em @wikifeat.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Idioma alterado: {value}',
        TKey.AVAILABLE_LANGS: 'Idiomas disponíveis: {values}',
        TKey.GET_PROMPT: 'Envie o título exato do artigo ou um link.',
        TKey.GET_ERROR: 'Não foi possível encontrar ou obter o artigo.',
        TKey.RENDERTEXT_PROMPT: 'Envie o texto que você quer exibir na imagem.',
        TKey.RENDERTEXT_TOO_LONG: 'O texto não cabe na imagem. Envie uma frase mais curta.',
        TKey.CANCEL_OK: 'Ação cancelada.',
        TKey.DISAMBIG_END: 'Sem mais opções.',
    },

    'pl': {
        TKey.ABOUT: (
            f"Dostępne komendy:\n"
            f"/{CMD_STATUS} — sprawdź status\n"
            f"/{CMD_RANDOM} — losowy wyróżniony artykuł\n"
            f"/{CMD_GET} — pobierz artykuł po linku lub tytule\n"
            f"/{CMD_RENDERTEXT} — utwórz obraz z tekstem\n"
            f"/{CMD_CANCEL} — anuluj\n"
            f"/{CMD_LIMIT} — dzienny limit (odnawia się codziennie o 00:00 UTC)\n"
            f"/{CMD_LANG} — wybierz język (choose language)\n"
            f"/{CMD_ABOUT} — o bocie\n"
            f"Możesz też po prostu wysłać tekst — bot odpowie artykułem (takie samo działanie jak po /{CMD_GET}). Możesz wysłać tytuł lub link."
        ),
        TKey.SPAM_BLOCK: 'Zbyt wiele zapytań.',
        TKey.LIMIT_REMAINING: 'Pozostałe zapytania: {count}',
        TKey.LIMIT_EXCEEDED: 'Limit dzienny wyczerpany.',
        TKey.NEED_SUBSCRIPTION: 'Zasubskrybuj @wikifeat.',
        TKey.STATUS_OK: 'ok',
        TKey.LANG_CHANGED: 'Język zmieniony: {value}',
        TKey.AVAILABLE_LANGS: 'Dostępne języki: {values}',
        TKey.GET_PROMPT: 'Wyślij dokładny tytuł artykułu lub link.',
        TKey.GET_ERROR: 'Nie udało się znaleźć lub uzyskać artykułu.',
        TKey.RENDERTEXT_PROMPT: 'Wyślij tekst, który ma się pojawić na obrazie.',
        TKey.RENDERTEXT_TOO_LONG: 'Tekst nie mieści się na obrazie. Wyślij krótszą frazę.',
        TKey.CANCEL_OK: 'Anulowano.',
        TKey.DISAMBIG_END: 'Brak kolejnych opcji.',
    },
}

for lang, data in BOT_TRANSLATIONS.items():
    TRANSLATIONS.setdefault(lang, {}).update(data)


def translate(language: str, key: TKey, **kwargs) -> str:
    lang_dict = TRANSLATIONS.get(language, TRANSLATIONS['en'])
    template = lang_dict.get(key, key.value)
    return template.format(**kwargs)


_UNKNOWN_AUTHOR_PATTERN = re.compile(
    r"(неизвест|аноним|не указан|unknown|anonym|unbekannt|inconnu|desconocid|sconosciut|desconhecid|nieznan|невядом|белгісіз"
    r"|dont know|don't know|not specified)",
    re.IGNORECASE
)


def is_unknown_author(text: str) -> bool:
    return bool(_UNKNOWN_AUTHOR_PATTERN.search(text))


PROCESSING_TRANSLATIONS = {
    'ru': {
        TKey.PROCESSING_REQUEST: 'Запрос обрабатывается...',
        TKey.PROCESSING_ERROR: 'Во время обработки запроса произошла ошибка.',
    },
    'en': {
        TKey.PROCESSING_REQUEST: 'Processing request...',
        TKey.PROCESSING_ERROR: 'An error occurred while processing the request.',
    },
    'de': {
        TKey.PROCESSING_REQUEST: 'Anfrage wird bearbeitet...',
        TKey.PROCESSING_ERROR: 'Bei der Verarbeitung der Anfrage ist ein Fehler aufgetreten.',
    },
    'fr': {
        TKey.PROCESSING_REQUEST: 'Traitement de la requête...',
        TKey.PROCESSING_ERROR: 'Une erreur est survenue lors du traitement de la requête.',
    },
    'es': {
        TKey.PROCESSING_REQUEST: 'Procesando solicitud...',
        TKey.PROCESSING_ERROR: 'Se produjo un error al procesar la solicitud.',
    },
    'it': {
        TKey.PROCESSING_REQUEST: 'Elaborazione della richiesta...',
        TKey.PROCESSING_ERROR: 'Si è verificato un errore durante l\'elaborazione della richiesta.',
    },
    'pt': {
        TKey.PROCESSING_REQUEST: 'Processando solicitação...',
        TKey.PROCESSING_ERROR: 'Ocorreu um erro ao processar a solicitação.',
    },
    'pl': {
        TKey.PROCESSING_REQUEST: 'Przetwarzanie żądania...',
        TKey.PROCESSING_ERROR: 'Wystąpił błąd podczas przetwarzania żądania.',
    },
}

for lang, data in PROCESSING_TRANSLATIONS.items():
    TRANSLATIONS.setdefault(lang, {}).update(data)

TRY_AGAIN_TRANSLATIONS = {
    'ru': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Попробовать ещё раз',
    },
    'en': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Try again',
    },
    'de': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Erneut versuchen',
    },
    'fr': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Réessayer',
    },
    'es': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Intentar de nuevo',
    },
    'it': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Riprova',
    },
    'pt': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Tentar novamente',
    },
    'pl': {
        TKey.TRY_AGAIN_THIS_PAGE: 'Spróbuj ponownie',
    },
}

for lang, data in TRY_AGAIN_TRANSLATIONS.items():
    TRANSLATIONS.setdefault(lang, {}).update(data)

WIKIMEDIA_COMMONS_TITLE_TRANSLATIONS = {
    'ru': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Викисклад',
    },
    'en': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Wikimedia Commons',
    },
    'de': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Wikimedia Commons',
    },
    'fr': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Wikimedia Commons',
    },
    'es': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Wikimedia Commons',
    },
    'it': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Wikimedia Commons',
    },
    'pt': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Wikimedia Commons',
    },
    'pl': {
        TKey.WIKIMEDIA_COMMONS_TITLE: 'Wikimedia Commons',
    },
}

for lang, data in WIKIMEDIA_COMMONS_TITLE_TRANSLATIONS.items():
    TRANSLATIONS.setdefault(lang, {}).update(data)

NAZI_REJECT_TRANSLATIONS = {
    'ru': {
        TKey.NAZI_REJECT_TEXT: (
            'Данная публикация носит исключительно историко-просветительский характер, '
            'направлена на осуждение преступлений нацизма и не преследует целей '
            'пропаганды или оправдания экстремистской идеологии.'
        ),
    },
    'en': {
        TKey.NAZI_REJECT_TEXT: (
            'This publication is intended solely for historical and educational purposes, '
            'aims to condemn the crimes of Nazism, and does not seek to promote or justify '
            'extremist ideology.'
        ),
    },
    'de': {
        TKey.NAZI_REJECT_TEXT: (
            'Diese Veröffentlichung dient ausschließlich historischen und '
            'bildungsbezogenen Zwecken, soll die Verbrechen des Nationalsozialismus '
            'verurteilen und verfolgt nicht das Ziel, extremistische Ideologien zu '
            'verbreiten oder zu rechtfertigen.'
        ),
    },
    'fr': {
        TKey.NAZI_REJECT_TEXT: (
            'Cette publication a un caractère exclusivement historique et éducatif, '
            'vise à condamner les crimes du nazisme et n’a pas pour but de promouvoir '
            'ou de justifier une idéologie extrémiste.'
        ),
    },
    'es': {
        TKey.NAZI_REJECT_TEXT: (
            'Esta publicación tiene un carácter exclusivamente histórico y educativo, '
            'está destinada a condenar los crímenes del nazismo y no persigue fines '
            'de propaganda ni de justificación de ideologías extremistas.'
        ),
    },
    'it': {
        TKey.NAZI_REJECT_TEXT: (
            'Questa pubblicazione ha esclusivamente finalità storiche ed educative, '
            'mira a condannare i crimini del nazismo e non intende promuovere né '
            'giustificare ideologie estremiste.'
        ),
    },
    'pt': {
        TKey.NAZI_REJECT_TEXT: (
            'Esta publicação tem caráter exclusivamente histórico e educativo, '
            'destina-se a condenar os crimes do nazismo e não tem como objetivo '
            'promover ou justificar ideologias extremistas.'
        ),
    },
    'pl': {
        TKey.NAZI_REJECT_TEXT: (
            'Publikacja ta ma wyłącznie charakter historyczny i edukacyjny, '
            'służy potępieniu zbrodni nazizmu i nie ma na celu propagowania ani '
            'usprawiedliwiania ideologii ekstremistycznych.'
        ),
    },
}

for lang, data in NAZI_REJECT_TRANSLATIONS.items():
    TRANSLATIONS.setdefault(lang, {}).update(data)
