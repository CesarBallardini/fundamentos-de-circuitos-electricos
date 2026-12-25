function problema_de_practica_14_15()
  % Problema de práctica 14.15 (Alexander y Sadiku, 3.ª ed., sección 14.10, p. 653): un adelanto de fase en barrido.
  % H = 2000/(2000 + 6000/(1 + jω·6e-3)): cero en 1/(6 kΩ·1 µF), polo en 4 veces esa frecuencia (figura 14.53).
  % Respuesta del libro: los diagramas de la figura 14.54.
  h = @(f) 2e3 / (2e3 + 6e3 / (1 + 1j * 2 * pi * f * 6e3 * 1e-6));
  wz = 1 / (6e3 * 1e-6);
  wp = (6e3 + 2e3) / (6e3 * 2e3 * 1e-6);
  f_max = sqrt(wz * wp) / (2 * pi);
  printf('H(0) = %.6g\n', 2e3 / 8e3);
  printf('H(∞) = %.6g\n', 1);
  printf('fz = %.6g Hz\n', wz / (2 * pi));
  printf('fp = %.6g Hz\n', wp / (2 * pi));
  printf('f de la fase máxima = %.6g Hz\n', f_max);
  printf('fase máxima = %.6g °\n', angle(h(f_max)) * 180 / pi);
  printf('|H| en 1 Hz = %.6g\n', abs(h(1)));
  printf('|H| en 1 kHz = %.6g\n', abs(h(1e3)));
  printf('fase en 1 kHz = %.6g °\n', angle(h(1e3)) * 180 / pi);
end
