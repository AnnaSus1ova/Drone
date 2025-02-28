// s =  [
//             "Москва, ул. Барклая",
//             "Мытищи, 4 Парковая",
//             [55.891470, 37.705063]
//         ]

function init () {
    // Создаем мультимаршрут.
    // var multiRoute = new ymaps.multiRouter.MultiRoute({
    //     referencePoints: s ,
    //     params: {
    //         routingMode: 'auto'
    //     }
    // });

    // ymaps.modules.require([
    //     'MultiRouteColorizer'
    // ], function (MultiRouteColorizer) {
    //     // Создаем объект, раскрашивающий линии сегментов маршрута.
    //     new MultiRouteColorizer(multiRoute);
    // });

    // Создаем карту.
    var myMap = new ymaps.Map('map', {
        center: [55.604778, 38.106308],
        zoom: 18,
        type: 'yandex#satellite',
        controls: []
    }, {
        buttonMaxWidth: 300
    });

    // Добавляем мультимаршрут на карту.
    myMap.geoObjects.add(multiRoute);
}

ymaps.ready(init);