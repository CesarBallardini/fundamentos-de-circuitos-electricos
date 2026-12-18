function ejemplo_19_10()
  % Ejemplo 19.10 (Alexander y Sadiku, 3.ª ed., sección 19.6, p. 870): parámetros z y g desde los de transmisión.
  A = 10; B = 1.5; C = 2; D = 4;
  dT = A * D - B * C;
  z = [A dT; 1 D] / C;
  g = [C -dT; 1 B] / A;
  z = limpio(z);
  g = limpio(g);
  printf('z11 = %.6g Ω\n', real(z(1)));
  printf('z12 = %.6g Ω\n', real(z(2)));
  printf('z21 = %.6g Ω\n', real(z(3)));
  printf('z22 = %.6g Ω\n', real(z(4)));
  printf('g11 = %.6g S\n', real(g(1)));
  printf('g12 = %.6g\n', real(g(2)));
  printf('g21 = %.6g\n', real(g(3)));
  printf('g22 = %.6g Ω\n', real(g(4)));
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
