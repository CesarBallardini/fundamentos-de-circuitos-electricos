function problema_6_72()
  % Problema 6.72 (Alexander y Sadiku, 3.ª ed., sección 6.6): dos integradores en cascada.
  % Figura 6.89: v1 = -50t V y vo = -(1/R2C2) int v1 = 2500 t^2 V, en t = 1.5 ms.
  t = 1.5e-3;                                   % s
  pendiente = -1 / (10e3 * 2e-6);               % V/s
  vo = -1 / (20e3 * 0.5e-6) * pendiente * t^2 / 2;   % V
  printf('vo(1.5 ms) = %.6g mV\n', vo * 1e3);
end
