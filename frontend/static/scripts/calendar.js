/* Calendar functionality for Sprint 1 */

document.addEventListener('DOMContentLoaded', function() {
    generateCalendar();
});

function generateCalendar() {
    const today = new Date();
    const year = today.getFullYear();
    const month = today.getMonth();
    
    const monthNames = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ];
    
    const firstDay = new Date(year, month, 1).getDay();
    const daysInMonth = new Date(year, month + 1, 0).getDate();
    
    let calendarHTML = `<h2>${monthNames[month]} ${year}</h2>`;
    calendarHTML += '<table><tr>';
    
    const dayNames = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    dayNames.forEach(day => {
        calendarHTML += `<th>${day}</th>`;
    });
    calendarHTML += '</tr><tr>';
    
    // Empty cells before first day
    for (let i = 0; i < firstDay; i++) {
        calendarHTML += '<td></td>';
    }
    
    // Days of month
    for (let day = 1; day <= daysInMonth; day++) {
        if ((firstDay + day - 1) % 7 === 0 && day !== 1) {
            calendarHTML += '</tr><tr>';
        }
        
        const isToday = day === today.getDate();
        const className = isToday ? ' style="background-color: #3498db; color: white;"' : '';
        calendarHTML += `<td${className}>${day}</td>`;
    }
    
    calendarHTML += '</tr></table>';
    
    document.getElementById('calendar').innerHTML = calendarHTML;
}
