function problema_19_58()
  % Problema 19.58 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros y y de transmisión desde dos ecuaciones.
  h = [1 2; -2 0.4];
  dh = det(h);
  y = [1 -h(1, 2); h(2, 1) dh] / h(1, 1);
  T = [-dh -h(1, 1); -h(2, 2) -1] / h(2, 1);
  y = limpio(y);
  T = limpio(T);
  printf('a) y11 = %.6g S\n', real(y(1)));
  printf('a) y12 = %.6g S\n', real(y(2)));
  printf('a) y21 = %.6g S\n', real(y(3)));
  printf('a) y22 = %.6g S\n', real(y(4)));
  printf('b) A = %.6g\n', real(T(1)));
  printf('b) B = %.6g Ω\n', real(T(2)));
  printf('b) C = %.6g S\n', real(T(3)));
  printf('b) D = %.6g\n', real(T(4)));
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
