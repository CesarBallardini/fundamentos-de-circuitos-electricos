function problema_19_59()
  % Problema 19.59 (Alexander y Sadiku, 3.ª ed., sección 19.6): los parámetros z, y, h y de transmisión desde los g.
  g = [0.06 -0.4; 0.2 2];
  dg = det(g);
  z = [1 -g(1, 2); g(2, 1) dg] / g(1, 1);
  y = [dg g(1, 2); -g(2, 1) 1] / g(2, 2);
  h = inv(g);
  T = [1 g(2, 2); g(1, 1) dg] / g(2, 1);
  z = limpio(z);
  y = limpio(y);
  h = limpio(h);
  T = limpio(T);
  printf('a) z11 = %.6g Ω\n', real(z(1)));
  printf('a) z12 = %.6g Ω\n', real(z(2)));
  printf('a) z21 = %.6g Ω\n', real(z(3)));
  printf('a) z22 = %.6g Ω\n', real(z(4)));
  printf('b) y11 = %.6g S\n', real(y(1)));
  printf('b) y12 = %.6g S\n', real(y(2)));
  printf('b) y21 = %.6g S\n', real(y(3)));
  printf('b) y22 = %.6g S\n', real(y(4)));
  printf('c) h11 = %.6g Ω\n', real(h(1)));
  printf('c) h12 = %.6g\n', real(h(2)));
  printf('c) h21 = %.6g\n', real(h(3)));
  printf('c) h22 = %.6g S\n', real(h(4)));
  printf('d) A = %.6g\n', real(T(1)));
  printf('d) B = %.6g Ω\n', real(T(2)));
  printf('d) C = %.6g S\n', real(T(3)));
  printf('d) D = %.6g\n', real(T(4)));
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
