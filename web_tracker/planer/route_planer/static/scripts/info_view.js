const buttonQuick = document.getElementById('quick-button');
const buttonAction = document.getElementById('action-button');
const buttonStatus = document.getElementById('status-button');
const buttonMessage = document.getElementById('message-button');

const displayQuick = document.getElementById('quick-display');
const displayAction = document.getElementById('action-display');
const displayStatus = document.getElementById('status-display');
const displayMessage = document.getElementById('message-display');

function updateFlightInfo(dataType) {
    switch (dataType) {
        case 'action':
            displayAction.style.display = "block";
            displayMessage.style.display = "none";
            displayStatus.style.display = "none";
            displayQuick.style.display = "none";
            break;
        case 'status':
            displayStatus.style.display = "block";
            displayAction.style.display = "none";
            displayMessage.style.display = "none";
            displayQuick.style.display = "none";
            break;
        case 'message':
            displayMessage.style.display = "block";
            displayAction.style.display = "none";
            displayStatus.style.display = "none";
            displayQuick.style.display = "none";
            break;
        default:
            displayQuick.style.display = "block";
            displayAction.style.display = "none";
            displayMessage.style.display = "none";
            displayStatus.style.display = "none";
            break;
    }
}

buttonQuick.addEventListener('click', () => updateFlightInfo('quick'));
buttonAction.addEventListener('click', () => updateFlightInfo('action'));
buttonStatus.addEventListener('click', () => updateFlightInfo('status'));
buttonMessage.addEventListener('click', () => updateFlightInfo('message'));