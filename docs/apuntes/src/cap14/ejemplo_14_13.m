function ejemplo_14_13()
  % Ejemplo 14.13 (Alexander y Sadiku, 3.ª ed., sección 14.8, pp. 647–648): pasabanda activo de 250 a 3000 Hz.
  % C2 = 1/(2πf1R), C1 = 1/(2πf2R), Rf/Ri = K(f1 + f2)/f2 (figura 14.45, R = 20 kΩ, Ri = 10 kΩ);
  % H = −(Rf/Ri)·sRC2/((1 + sRC2)(1 + sRC1)).
  % Respuesta del libro: C2 = 31.83 nF, C1 = 2.65 nF, Rf = 108.3 kΩ; |H| = 7.657 y 7.630 en 250 y 3000 Hz
  % (aproximados: sin aproximar, 7.634 en las dos).
  R = 20e3;
  f1 = 250;
  f2 = 3000;
  K = 10;
  Ri = 10e3;
  C2 = 1 / (2 * pi * f1 * R);
  C1 = 1 / (2 * pi * f2 * R);
  ganancia = K * (f1 + f2) / f2;   % Rf/Ri, ecuación (14.73)
  h = @(f) -ganancia * (2i * pi * f) * R * C2 / ((1 + 2i * pi * f * R * C2) * (1 + 2i * pi * f * R * C1));
  printf('C2 = %.6g nF\n', C2 * 1e9);
  printf('C1 = %.6g nF\n', C1 * 1e9);
  printf('Rf/Ri = %.6g\n', ganancia);
  printf('Rf = %.6g kΩ\n', ganancia * Ri / 1e3);
  printf('|H| en 250 Hz = %.6g\n', abs(h(f1)));
  printf('|H| en 3000 Hz = %.6g\n', abs(h(f2)));
end
