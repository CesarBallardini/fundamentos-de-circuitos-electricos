function problema_4_22()
  % Problema 4.22 (Alexander y Sadiku, 3.ª ed., sección 4.4): transformaciones a los dos lados.
  % Izquierda: -10 V con 10 ohm -> -1 A; derecha: 2 A con 10 ohm; 1 A sobre 10 || 10 || 4 ohm.
  i_izquierda = -2 * 5 / (5 + 5);    % -10 V con 10 ohm -> -1 A con 10 ohm
  i_derecha = 20 / 10;               % 20 V con 10 ohm -> 2 A con 10 ohm
  vm = (i_izquierda + i_derecha) / (1 / 10 + 1 / 10 + 1 / 4);
  printf('i = %.6g A\n', vm / 4);
end
