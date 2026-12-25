function ejemplo_14_14()
  % Ejemplo 14.14 (Alexander y Sadiku, 3.ª ed., sección 14.9, p. 651): escalamiento de un Butterworth de cuarto orden.
  % Kf = 2π·50 kHz, Km = 10⁴; L' = (Km/Kf)L y C' = C/(KmKf) (figura 14.48).
  % Respuesta del libro: L1' = 58.82 mH, L2' = 24.35 mH, C1' = 243.5 pF, C2' = 588.2 pF.
  Kf = 2 * pi * 50e3;
  Km = 10e3 / 1;
  printf('Km = %.6g\n', Km);
  printf('Kf = %.6g\n', Kf);
  printf('L1'' = %.6g mH\n', Km / Kf * 1.848 * 1e3);
  printf('L2'' = %.6g mH\n', Km / Kf * 0.765 * 1e3);
  printf('C1'' = %.6g pF\n', 0.765 / (Km * Kf) * 1e12);
  printf('C2'' = %.6g pF\n', 1.848 / (Km * Kf) * 1e12);
  e = {10e3, 0.765 / (Km * Kf), Km / Kf * 1.848, 1.848 / (Km * Kf), Km / Kf * 0.765};   % R, C1', L1', C2', L2'
  printf('|H| en 50 kHz = %.6g\n', abs(h_escalera(2 * pi * 50e3, e{:})));
  printf('|H| en 100 kHz = %.6g\n', abs(h_escalera(2 * pi * 100e3, e{:})));
end

function h = h_escalera(omega, r, c1, l1, c2, l2)
  % Vo/Vs de la escalera: r en serie, c1 a tierra, l1 en serie, c2 a tierra, l2 y la carga r.
  s = 1j * omega;
  z = l2 * s + r;
  zc2 = 1 / (c2 * s + 1 / z);
  z1 = l1 * s + zc2;
  zc1 = 1 / (c1 * s + 1 / z1);
  h = zc1 / (r + zc1) * (zc2 / z1) * (r / z);
end
