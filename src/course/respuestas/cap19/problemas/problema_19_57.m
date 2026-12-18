function problema_19_57()
  % Problema 19.57 (Alexander y Sadiku, 3.ª ed., sección 19.6): los otros cinco conjuntos desde los de transmisión.
  T = [3 20; 1 7];

  A = T(1, 1); B = T(1, 2); C = T(2, 1); D = T(2, 2);
  dT = A * D - B * C;
  z = [A dT; 1 D] / C;
  y = [D -dT; -1 A] / B;
  h = [B dT; -1 C] / D;
  g = [C -dT; 1 B] / A;
  t = [D B; C A] / dT;
  z = limpio(z);
  y = limpio(y);
  h = limpio(h);
  g = limpio(g);
  t = limpio(t);
  printf('z11 = %.6g Ω\n', real(z(1)));
  printf('z12 = %.6g Ω\n', real(z(2)));
  printf('z21 = %.6g Ω\n', real(z(3)));
  printf('z22 = %.6g Ω\n', real(z(4)));
  printf('y11 = %.6g S\n', real(y(1)));
  printf('y12 = %.6g S\n', real(y(2)));
  printf('y21 = %.6g S\n', real(y(3)));
  printf('y22 = %.6g S\n', real(y(4)));
  printf('h11 = %.6g Ω\n', real(h(1)));
  printf('h12 = %.6g\n', real(h(2)));
  printf('h21 = %.6g\n', real(h(3)));
  printf('h22 = %.6g S\n', real(h(4)));
  printf('g11 = %.6g S\n', real(g(1)));
  printf('g12 = %.6g\n', real(g(2)));
  printf('g21 = %.6g\n', real(g(3)));
  printf('g22 = %.6g Ω\n', real(g(4)));
  printf('a = %.6g\n', real(t(1)));
  printf('b = %.6g Ω\n', real(t(2)));
  printf('c = %.6g S\n', real(t(3)));
  printf('d = %.6g\n', real(t(4)));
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
