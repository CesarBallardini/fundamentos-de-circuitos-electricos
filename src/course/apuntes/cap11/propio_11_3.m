function propio_11_3()
  % Ejemplo propio 11.3 (sección 11.4): el valor eficaz de una corriente con armónicos (datos supuestos).
  % Irms = √ΣIk²; P = V I1 cos 20°; S = V Irms; fp = P/S; pico por grilla y bisección de di/dt.
  % Resultado de los apuntes: Irms = 106.77 A, THD = 37.4 %, P = 21.61 kW, S = 24.56 kVA, fp = 0.880, pico 190.74 A.
  V = 230; F = 50;                              % V rms, Hz
  k = [1 3 5 7]; Ik = [100 30 20 10]; fk = [-20 40 -70 15];   % orden, A rms, °
  w = 2 * pi * F; T = 1 / F;
  i_de = @(t) sqrt(2) * Ik * cos(k' * w * t + deg2rad(fk'));
  di_de = @(t) -sqrt(2) * (Ik .* k * w) * sin(k' * w * t + deg2rad(fk'));
  Irms = sqrt(sum(Ik.^2));
  thd = sqrt(sum(Ik(2:end).^2)) / Ik(1);
  P = V * Ik(1) * cosd(20);
  S = V * Irms;
  t = linspace(0, T, 200001);
  i = i_de(t);
  [~, n] = max(i);
  a = t(n - 1); b = t(n + 1);
  for iter = 1:60
    m = (a + b) / 2;
    if sign(di_de(m)) == sign(di_de(a))
      a = m;
    else
      b = m;
    end
  end
  t_pico = (a + b) / 2;
  pico = abs(i_de(t_pico));
  v = V * sqrt(2) * cos(w * t);
  printf('Irms = %.6g A\n', Irms);
  printf('THD = %.6g %%\n', 100 * thd);
  printf('P = %.6g kW\n', P / 1e3);
  printf('S = %.6g kVA\n', S / 1e3);
  printf('fp = %.6g\n', P / S);
  printf('fp de desplazamiento = %.6g\n', cosd(20));
  printf('pérdidas respecto de la fundamental = %.6g\n', Irms^2 / Ik(1)^2);
  printf('pico = %.6g A\n', pico);
  printf('t del pico = %.6g ms\n', 1e3 * t_pico);
  printf('factor de cresta = %.6g\n', pico / Irms);
  printf('Irms numérico = %.6g A\n', sqrt(mean(i(1:end-1).^2)));
  printf('P numérico = %.6g kW\n', mean(v(1:end-1) .* i(1:end-1)) / 1e3);
end
