function propio_7_1()
  % Ejemplo propio 7.1: el resistor de descarga de una unidad de capacitor.
  % 5 µF cargados a V0 = √2 · 13.2/√3 kV; requisitos: 75 V en 600 s (IEC 60871-1) y 50 V en 300 s (IEEE Std 18).
  % Resultados de los apuntes: R ≤ 24.2 MΩ (IEC), R ≤ 11.2 MΩ (IEEE); con 20 MΩ, τ = 100 s, 497 s hasta 75 V, 5.91 kV al minuto, 0.54 mA, 2.9 W y 290.4 J.
  C = 5e-6;
  V_fase = 13.2e3 / sqrt(3);   % valor eficaz
  V0 = sqrt(2) * V_fase;
  R = 20e6; tau = R * C;
  printf('V0 = %.6g kV\n', V0 / 1e3);
  printf('R máx IEC = %.6g MΩ\n', 600 / log(V0 / 75) / C / 1e6);
  printf('R máx IEEE = %.6g MΩ\n', 300 / log(V0 / 50) / C / 1e6);
  printf('τ = %.6g s\n', tau);
  printf('t hasta 75 V = %.6g s\n', tau * log(V0 / 75));
  printf('v(60 s) = %.6g kV\n', V0 * exp(-60 / tau) / 1e3);
  printf('I0 = %.6g mA\n', V0 / R * 1e3);
  printf('P en servicio = %.6g W\n', V_fase^2 / R);
  printf('W = %.6g J\n', 0.5 * C * V0^2);
end
