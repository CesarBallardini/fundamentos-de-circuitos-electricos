function problema_de_practica_6_5()
  % Problema de práctica 6.5 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 222): energía de dos capacitores en cd.
  % Figura 6.13 en cd: capacitores abiertos, serie 1 + 3 + 6 kΩ con 10 V.
  % Respuesta del libro: 405 µJ y 90 µJ.
  i = 10 / (1e3 + 3e3 + 6e3);   % A
  v10 = 10 - 1e3 * i;           % V, tensión del nodo a (capacitor de 10 µF)
  v20 = 3e3 * i;                % V, tensión del resistor de 3 kΩ (capacitor de 20 µF)
  printf('i = %.6g mA\n', i * 1e3);
  printf('v 10 µF = %.6g V\n', v10);
  printf('v 20 µF = %.6g V\n', v20);
  printf('w 10 µF = %.6g µJ\n', 0.5 * 10e-6 * v10^2 * 1e6);
  printf('w 20 µF = %.6g µJ\n', 0.5 * 20e-6 * v20^2 * 1e6);
end
