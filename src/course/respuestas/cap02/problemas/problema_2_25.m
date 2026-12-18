function problema_2_25()
  % Problema 2.25 (Alexander y Sadiku, 3.ª ed., sección 2.4): una fuente controlada entre dos redes.
  % Ley de Ohm en la red izquierda; la fuente controlada en la derecha (figura 2.89).
  Vo = 5e-3 * 10e3;                             % V
  v = 0.01 * Vo * (5e3 * 20e3 / (5e3 + 20e3));  % tensión del paralelo, V
  printf('i 20 kΩ = %.6g A\n', v / 20e3);
  printf('v 20 kΩ = %.6g V\n', v);
  printf('p 20 kΩ = %.6g W\n', v^2 / 20e3);
end
