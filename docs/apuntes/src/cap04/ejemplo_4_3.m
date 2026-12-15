function ejemplo_4_3()
  % Ejemplo 4.3 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 131): superposición con dos fuentes.
  % 3 A abierta: divisor de tensión; 6 V en corto: divisor de corriente; v = v1 + v2.
  % Respuesta del libro: v1 = 2 V, v2 = 8 V, v = 10 V.
  v1 = 4 / (4 + 8) * 6;   % 3 A abierta: divisor de tensión
  i3 = 8 / (4 + 8) * 3;   % 6 V en corto: divisor de corriente
  v2 = 4 * i3;
  printf('v = %.6g V\n', v1 + v2);
  printf('v por 6 V = %.6g V\n', v1);
  printf('v por 3 A = %.6g V\n', v2);
end
