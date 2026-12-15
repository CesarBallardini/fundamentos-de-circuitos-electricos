function problema_19_70()
  % Problema 19.70 (Alexander y Sadiku, 3.ª ed., sección 19.7): conexión paralelo-serie de dos redes z.
  % Figura 19.117.
  g = g_de_z([25 20; 5 10]) + g_de_z([50 25; 25 30]);
  g = limpio(g);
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

function g = g_de_z(z)
  % Parámetros g desde los z (tabla 19.1).
  g = [1 -z(1, 2); z(2, 1) det(z)] / z(1, 1);
end
