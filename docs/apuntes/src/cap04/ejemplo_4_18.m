function ejemplo_4_18()
  % Ejemplo 4.18 (Alexander y Sadiku, 3.ª ed., sección 4.10, pp. 159–160): galvanómetro en un puente desequilibrado.
  % RTh = 3k || 1k + 400 || 600; VTh = v1 - v2 (divisores); I = VTh/(RTh + 40 ohm).
  % Respuesta del libro: RTh = 990 ohm, VTh = -77 V, I = -74.76 mA.
  r_th = 3e3 * 1e3 / (3e3 + 1e3) + 400 * 600 / (400 + 600);
  v1 = 1e3 / (1e3 + 3e3) * 220;     % divisor de la izquierda
  v2 = 600 / (600 + 400) * 220;     % divisor de la derecha
  vth = v1 - v2;
  printf('RTh = %.6g Ω\n', r_th);
  printf('VTh = %.6g V\n', vth);
  printf('I = %.6g mA\n', vth / (r_th + 40) * 1e3);
end
