function problema_19_68()
  % Problema 19.68 (Alexander y Sadiku, 3.ª ed., sección 19.7): parámetros h de dos π en paralelo.
  % Figura 19.115.
  y = y_pi(0.5, 0.5, 0.5) + y_pi(1, 1, 1);   % en paralelo se suman los y
  dy = det(y);
  h = [1 -y(1, 2); y(2, 1) dy] / y(1, 1);
  h = limpio(h);
  printf('h11 = %.6g Ω\n', real(h(1)));
  printf('h12 = %.6g\n', real(h(2)));
  printf('h21 = %.6g\n', real(h(3)));
  printf('h22 = %.6g S\n', real(h(4)));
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

function y = y_pi(ya, yb, yc)
  % Parámetros y de una pi: ya en el puerto 1, yb en serie, yc en el puerto 2.
  y = [ya + yb, -yb; -yb, yb + yc];
end
