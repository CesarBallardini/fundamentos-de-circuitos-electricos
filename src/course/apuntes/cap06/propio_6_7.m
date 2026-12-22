function propio_6_7()
  % Ejemplo propio 6.7 (apuntes del capítulo 6, sección 6.6.1): el integrador de una bobina de Rogowski.
  % M = 1 µH, 1 kA a 50 Hz, R = 40 kΩ, C = 100 nF, desplazamiento de 1 mV, Rf = 10 MΩ.
  % Resultado de los apuntes: 0.444 V, 0.354 V, 10 V; 0.25 V/s, 48 s; 0.251 V, 314.
  M = 1e-6; R = 40e3; C = 100e-9; Rf = 10e6;   % H, Ω, F, Ω
  omega = 2 * pi * 50;                         % rad/s
  Im = 1e3 * sqrt(2);                          % A, pico de 1 kA eficaces
  RC = R * C;                                  % s
  desplazamiento = 1e-3;                       % V
  pendiente = desplazamiento / RC;             % V/s
  printf('a) v bobina pico = %.6g V\n', M * omega * Im);
  printf('a) escala = %.6g V/kA\n', M / RC * 1e3);
  printf('a) vo pico nominal = %.6g V\n', M / RC * Im);
  printf('a) vo pico en falla = %.6g V\n', M / RC * 40e3);
  printf('b) pendiente = %.6g V/s\n', pendiente);
  printf('b) t hasta 12 V = %.6g s\n', 12 / pendiente);
  printf('c) vo en cd = %.6g V\n', desplazamiento * (1 + Rf / R));
  printf('c) ωRfC = %.6g\n', omega * Rf * C);
end
