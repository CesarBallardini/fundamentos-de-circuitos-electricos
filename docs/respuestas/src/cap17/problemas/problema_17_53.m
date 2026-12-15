function problema_17_53()
  % Problema 17.53 (Alexander y Sadiku, 3.ª ed., sección 17.6): f = e^(−t) en 0 < t < 1, serie exponencial.
  % cn = (1 - e^-1)/(1 + j 2 n pi).
  T = 1;   % período [s]
  c0 = 1 - exp(-1);   % valor medio (cd)
  cn = @(n) (1 - exp(-1)) ./ (1 + 2j * pi * n);   % coeficientes complejos (n >= 1)
  printf('cn = %s\n', '$\dfrac{1 - e^{-1}}{1 + j2n\pi}$');
  printf('c0 = %s\n', texto(limpio(c0)));
  printf('c1…c3 = %s\n', texto(limpio(cn(1:3))));
  printf('f(t) = %s\n', '$\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{0.6321}{1 + j2n\pi}e^{j2n\pi t}$');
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
