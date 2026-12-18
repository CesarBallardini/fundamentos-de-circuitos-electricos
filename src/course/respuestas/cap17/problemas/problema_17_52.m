function problema_17_52()
  % Problema 17.52 (Alexander y Sadiku, 3.ª ed., sección 17.6): f = e^t en −π < t < π, serie exponencial.
  % cn = (-1)^n (1 + j n) senh(pi)/(pi (1 + n^2)).
  T = 2 * pi;   % período [s]
  c0 = sinh(pi) / pi;   % valor medio (cd)
  cn = @(n) (-1).^n * sinh(pi) .* (1 + 1j * n) ./ (pi * (1 + n.^2));   % coeficientes complejos (n >= 1)
  printf('cn = %s\n', '$\dfrac{(-1)^n\,\text{senh}\,\pi}{\pi(1 - jn)} = \dfrac{(-1)^n(1 + jn)\,\text{senh}\,\pi}{\pi(1 + n^2)}$');
  printf('c0 = %s\n', texto(limpio(c0)));
  printf('c1…c3 = %s\n', texto(limpio(cn(1:3))));
  printf('f(t) = %s\n', '$\dfrac{\text{senh}\,\pi}{\pi}\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{(-1)^n}{1 - jn}e^{jnt}$');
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
