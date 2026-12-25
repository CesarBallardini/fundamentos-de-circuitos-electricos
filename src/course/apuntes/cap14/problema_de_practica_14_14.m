function problema_de_practica_14_14()
  % Problema de práctica 14.14 (Alexander y Sadiku, 3.ª ed., sección 14.9, p. 651): un Butterworth de tercer orden.
  % Kf = 2π·10⁴, Km = 1/(Kf·15 nF); R' = Km, L' = 2Km/Kf (figura 14.49).
  % Respuesta del libro: R' = 1 061 kΩ (errata: 1.061 kΩ), C' = 15 nF, L' = 33.77 mH.
  Kf = 2 * pi * 1e4;
  Km = 1 / (Kf * 15e-9);
  e = {Km, 15e-9, Km / Kf * 2, 15e-9};   % R', C1', L', C2'
  printf('Km = %.6g\n', Km);
  printf('Kf = %.6g\n', Kf);
  printf('R'' = %.6g kΩ\n', Km / 1e3);
  printf('L'' = %.6g mH\n', Km / Kf * 2 * 1e3);
  printf('|H| en 10 kHz = %.6g\n', abs(h_escalera(2 * pi * 10e3, e{:})));
  printf('|H| en 20 kHz = %.6g\n', abs(h_escalera(2 * pi * 20e3, e{:})));
end

function h = h_escalera(omega, r, c1, ind, c2)
  % Vo/Vs de la escalera: r en serie, c1 a tierra, ind en serie, c2 a tierra y la carga r.
  s = 1j * omega;
  zc2 = 1 / (c2 * s + 1 / r);
  z1 = ind * s + zc2;
  zc1 = 1 / (c1 * s + 1 / z1);
  h = zc1 / (r + zc1) * (zc2 / z1);
end
