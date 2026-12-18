function problema_19_75()
  % Problema 19.75 (Alexander y Sadiku, 3.ª ed., sección 19.7): una red z y una red y en cascada.
  % Figura 19.121.
  za = [8 6; 4 5];
  yb = [8 -4; 2 10];
  Ta = [za(1, 1) det(za); 1 za(2, 2)] / za(2, 1);
  Tb = -[yb(2, 2) 1; det(yb) yb(1, 1)] / yb(2, 1);
  T = Ta * Tb;

  A = T(1, 1); B = T(1, 2); C = T(2, 1); D = T(2, 2);
  dT = A * D - B * C;
  y = [D -dT; -1 A] / B;
  y = limpio(y);
  printf('a) y11 = %.6g S\n', real(y(1)));
  printf('a) y12 = %.6g S\n', real(y(2)));
  printf('a) y21 = %.6g S\n', real(y(3)));
  printf('a) y22 = %.6g S\n', real(y(4)));
  printf('b) Vo/Vi = %.6g\n', real(2 / (A * 2 + B)));
end

function v = limpio(m)
  % Los valores de m por filas, sin el redondeo: un valor menor que 1e-10 veces el mayor es 0, y una parte real
  % o imaginaria menor que 1e-11 veces su valor también (y + 0 quita el signo de -0).
  v = reshape(m.', 1, []);
  v(abs(v) <= 1e-10 * max(abs(v))) = 0;
  re = real(v);
  im = imag(v);
  re(abs(re) <= 1e-11 * abs(v)) = 0;
  im(abs(im) <= 1e-11 * abs(v)) = 0;
  v = complex(re + 0, im + 0);
end
