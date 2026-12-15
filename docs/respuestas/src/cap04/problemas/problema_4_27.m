function problema_4_27()
  % Problema 4.27 (Alexander y Sadiku, 3.ª ed., sección 4.4): tensión del resistor de 12 Ω.
  % Izquierda: 40 V con 8 ohm; derecha: 200 V con 20 ohm; un lazo de 40 ohm.
  v_izquierda = (50 / 10) * (10 * 40 / (10 + 40));   % 40 V con 8 ohm
  v_derecha = (40 / 20 + 8) * 20;                   % 200 V con 20 ohm
  i = (v_izquierda - v_derecha) / (8 + 12 + 20);
  printf('vx = %.6g V\n', 12 * i);
end
