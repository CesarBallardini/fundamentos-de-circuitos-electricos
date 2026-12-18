function ejemplo_2_17()
  % Ejemplo 2.17 (Alexander y Sadiku, 3.ª ed., sección 2.8, p. 64): un voltímetro de cuatro rangos.
  % Mecanismo de 100 µA y 2 kΩ; multiplicadores Rn = Vfs/Ifs - Rm (ecuación 2.60).
  % Respuesta del libro: R1 = 8 kΩ, R2 = 48 kΩ, R3 = 498 kΩ, R4 = 998 kΩ; 10 kΩ/V.
  I_fs = 100e-6;
  R_m = 2e3;
  V_fs = [1 5 50 100];
  for k = 1:numel(V_fs)
    printf('R%d = %.6g kΩ\n', k, (V_fs(k) / I_fs - R_m) / 1e3);
  end
  printf('sensibilidad = %.6g kΩ/V\n', 1 / I_fs / 1e3);
end
