function problema_de_practica_14_16()
  % Problema de práctica 14.16 (Alexander y Sadiku, 3.ª ed., sección 14.10, p. 655): Bode de un RLC en paralelo.
  % Vo = 1 A/(1/R + jωC + 1/jωL) con R = 1 kΩ, L = 0.4 mH, C = 1 µF (figura 14.57).
  % Respuesta del libro: los diagramas de la figura 14.58.
  R = 1e3; L = 0.4e-3; C = 1e-6;
  vo = @(f) 1 / (1 / R + 1j * 2 * pi * f * C + 1 / (1j * 2 * pi * f * L));
  omega0 = 1 / sqrt(L * C);
  printf('f0 = %.6g kHz\n', omega0 / (2 * pi) / 1e3);
  printf('Vo en f0 = %.6g dB\n', 20 * log10(R));
  printf('Q = %.6g\n', R * sqrt(C / L));
  printf('B = %.6g Hz\n', 1 / (R * C) / (2 * pi));
  printf('Vo en 1 kHz = %.6g dB\n', 20 * log10(abs(vo(1e3))));
  printf('fase en 1 kHz = %.6g °\n', angle(vo(1e3)) * 180 / pi);
  printf('Vo en 100 kHz = %.6g dB\n', 20 * log10(abs(vo(100e3))));
  printf('fase en 100 kHz = %.6g °\n', angle(vo(100e3)) * 180 / pi);
end
