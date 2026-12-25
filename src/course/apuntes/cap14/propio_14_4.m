function propio_14_4()
  % Ejemplo propio 14.4: el filtro de quinta armónica a otra frecuencia y a otra tensión (datos supuestos).
  % El filtro del ejemplo propio 14.3 escalado con (14.86): R' = Km·R, L' = (Km/Kf)·L, C' = C/(Km·Kf).
  % Resultado de los apuntes: a) 125.77 mH, 2.5325 µF, 282 Hz; b) 0.055714 Ω, 1.5093 mH, 303.90 µF, 235 Hz;
  % c) 1.2577 mH, 253.25 µF, 282 Hz; Q = 40 y 17.424 Mvar en los tres.
  X_C = 1000 / (1 - 1 / 4.7^2);
  X_L = X_C / 4.7^2;
  W = 2 * pi * 50;
  R = 4.7 * X_L / 40; L = X_L / W; C = 1 / (W * X_C);
  casos = {'a) 60 Hz', 'b) 13.2 kV', 'c) 13.2 kV y 60 Hz'};
  datos = [1.2, 1, 132; 1, 0.01, 13.2; 1.2, 0.01, 13.2];
  for k = 1:3
    kf = datos(k, 1); km = datos(k, 2); v = datos(k, 3);
    r = km * R; l = km / kf * L; c = C / (km * kf);
    w1 = kf * W;
    f_t = 1 / (2 * pi * sqrt(l * c));
    x_f = abs(w1 * l - 1 / (w1 * c));
    printf('%s: R'' = %.6g Ω\n', casos{k}, r);
    printf('%s: L'' = %.6g mH\n', casos{k}, l * 1e3);
    printf('%s: C'' = %.6g µF\n', casos{k}, c * 1e6);
    printf('%s: ft = %.6g Hz\n', casos{k}, f_t);
    printf('%s: Q = %.6g\n', casos{k}, 2 * pi * f_t * l / r);
    printf('%s: |XL − XC| a la fundamental = %.6g Ω\n', casos{k}, x_f);
    printf('%s: |Zf| a la fundamental = %.6g Ω\n', casos{k}, abs(r + 1i * (w1 * l - 1 / (w1 * c))));
    printf('%s: potencia reactiva = %.6g Mvar\n', casos{k}, v^2 / x_f);
  end
end
