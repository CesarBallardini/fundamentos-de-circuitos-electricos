function ejemplo_4_6()
  % Ejemplo 4.6 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 137): reducción por transformación de fuentes.
  % 3 A con 4 Ω y 2 Ω pasa a -2 A con 6 Ω; 12 V con 3 Ω pasa a 4 A con 3 Ω; divisor de corriente.
  % Respuesta del libro: i = 0.4 A, vo = 3.2 V.
  i_izquierda = -12 / (4 + 2);         % 3 A con 4 ohm -> 12 V (+ abajo); con 2 ohm -> -2 A con 6 ohm
  i_derecha = 12 / 3;                  % 12 V con 3 ohm -> 4 A con 3 ohm
  r = 1 / (1/6 + 1/3);                 % 6 ohm en paralelo con 3 ohm
  i = (i_izquierda + i_derecha) * r / (r + 8);   % divisor de corriente entre 2 ohm y 8 ohm
  printf('i = %.6g A\n', i);
  printf('vo = %.6g V\n', 8 * i);
end
