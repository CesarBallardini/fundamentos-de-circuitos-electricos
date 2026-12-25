function propio_14_1()
  % Ejemplo propio 14.1: el filtro antialiasing de una unidad de medición fasorial (datos supuestos).
  % Butterworth de segundo orden con fc = 400 Hz, H = 1/(1 + j√2 f/fc − (f/fc)²), realizado como RLC en serie con la
  % salida en C = 1 µF: L = 1/(ωn²C), R = 2ζ√(L/C), ζ = 1/√2.
  % Resultado de los apuntes: −19.14 dB en 1200 Hz, −30.76 dB en 2350 Hz, 0.99988∠−10.18° en 50 Hz,
  % L = 158.31 mH, R = 562.70 Ω.
  fc = 400; C = 1e-6;
  h = @(f) 1 ./ (1 + 1i * sqrt(2) * f / fc - (f / fc).^2);
  db = @(x) 20 * log10(abs(x));
  fase = @(f) angle(h(f)) * 180 / pi;
  wn = 2 * pi * fc;
  L = 1 / (wn^2 * C);
  printf('f de −3.01 dB = %.6g Hz\n', fzero(@(f) abs(h(f)) - 1 / sqrt(2), [100, 1000]));
  printf('H en 1200 Hz = %.6g dB\n', db(h(1200)));
  printf('asíntota en 1200 Hz = %.6g dB\n', -40 * log10(1200 / fc));
  printf('H en 2350 Hz = %.6g dB\n', db(h(2350)));
  printf('primer orden en 2350 Hz = %.6g dB\n', db(1 / (1 + 1i * 2350 / fc)));
  printf('ganancia en 50 Hz = %.6g\n', abs(h(50)));
  printf('fase en 50 Hz = %.6g °\n', fase(50));
  printf('fase en 49.5 Hz = %.6g °\n', fase(49.5));
  printf('fase en 50.5 Hz = %.6g °\n', fase(50.5));
  printf('L = %.6g mH\n', L * 1e3);
  printf('R = %.6g Ω\n', 2 / sqrt(2) * sqrt(L / C));
end
