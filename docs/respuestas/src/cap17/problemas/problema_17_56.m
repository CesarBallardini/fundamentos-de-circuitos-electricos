function problema_17_56()
  % Problema 17.56 (Alexander y Sadiku, 3.ª ed., sección 17.6): 10 + Σ (cos nπt + n sen nπt)/(n² + 1), exponencial.
  % cn = 1/(2 (1 + j n)), c0 = 10.
  T = 2;   % período [s]
  c0 = 10;   % valor medio (cd)
  cn = @(n) 1 ./ (2 * (1 + 1j * n));   % coeficientes complejos (n >= 1)
  printf('cn = %s\n', '$\dfrac{1 - jn}{2(n^2 + 1)} = \dfrac{1}{2(1 + jn)}$, $c_0 = 10$');
  printf('f(t) = %s\n', '$10 + \displaystyle\sum_{n \neq 0}\dfrac{1}{2(1 + jn)}e^{jn\pi t}$');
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
