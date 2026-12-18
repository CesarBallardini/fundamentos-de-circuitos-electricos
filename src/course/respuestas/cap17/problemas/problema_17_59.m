function problema_17_59()
  % Problema 17.59 (Alexander y Sadiku, 3.ª ed., sección 17.6): la cuadrada h de ±2 a partir del tren de pulsos f.
  % h(t) = 4 f(pi t) - 2: ck = -4j/(k pi) para k impar.
  T = 2;   % período [s]
  c0 = 0;   % valor medio (cd)
  cn = @(n) -4j ./ (n * pi) .* mod(n, 2);   % coeficientes complejos (n >= 1)
  printf('h(t) = %s\n', '$\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{4j\,e^{-j(2n+1)\pi t}}{(2n+1)\pi}$');
  printf('ck (k impar) = %s\n', '$-\dfrac{4j}{k\pi}$');
  printf('c1, c3 = %s\n', texto(limpio(cn([1 3]))));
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
