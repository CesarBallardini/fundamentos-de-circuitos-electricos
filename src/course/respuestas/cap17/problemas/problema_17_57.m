function problema_17_57()
  % Problema 17.57 (Alexander y Sadiku, 3.ª ed., sección 17.6): an = 6/(n³ − 2), bn = 0 y ωn = 50n en forma exponencial.
  % cn = 3/(n^3 - 2), c0 = -3; w0 = 50 rad/s.
  T = 2 * pi / 50;   % período [s]
  c0 = -3;   % valor medio (cd)
  cn = @(n) 3 ./ (n.^3 - 2);   % coeficientes complejos (n >= 1)
  printf('cn = %s\n', '$\dfrac{3}{\lvert n\rvert^3 - 2}$, $n \neq 0$; $c_0 = a_0 = -3$');
  printf('f(t) = %s\n', '$-3 + \displaystyle\sum_{n \neq 0}\dfrac{3}{\lvert n\rvert^3 - 2}e^{j50nt}$');
  printf('c0 = %s\n', texto(limpio(c0)));
  printf('c1…c3 = %s\n', texto(limpio(cn(1:3))));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
