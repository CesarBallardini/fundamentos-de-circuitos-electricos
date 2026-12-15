function problema_18_49()
  % Problema 18.49 (Alexander y Sadiku, 3.ª ed., sección 18.4): inductores acoplados con una senoide.
  % Fuente cos t V; 2 H y 1 H acoplados (M = 1 H) en serie; 2 Ω a tierra entre ellos y 1 Ω (vo) al final.
  % Planteo: Mallas a ω = 1: (2 + j2)I1 − (2 + j)I2 = 1 y −(2 + j)I1 + (3 + j)I2 = 0 (la corriente de malla 2 sale
  % por el punto del segundo inductor, así que el término mutuo resta); vo = I2·1 Ω.
  w = 1;   % rad/s
  L1 = 2; L2 = 1; M = 1; R_a = 2; R_b = 1;   % H, H, H, Ω (a tierra), Ω (carga)
  Z = [R_a + 1i * w * L1,     -(R_a + 1i * w * M);
       -(R_a + 1i * w * M),   R_a + R_b + 1i * w * L2];
  I = Z \ [1; 0];
  vo = I(2) * R_b;
  texto = ['$', sprintf('%.4g', abs(vo)), '\cos(t - ', sprintf('%.2f', -angle(vo) * 180 / pi), '^\circ)$'];
  printf('Vo = %.6g%+.6gi V\n', real(vo), imag(vo));
  printf('vo(t) = %s V\n', texto);
end
