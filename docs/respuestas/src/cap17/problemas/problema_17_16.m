function problema_17_16()
  % Problema 17.16 (Alexander y Sadiku, 3.ª ed., sección 17.2): la triangular v2 a partir de la serie de v1.
  % v2(t) = 2 v1((t + 1)/2) - 1: bn = 8 (-1)^((n-1)/2)/(n^2 pi^2) para n impar.
  T = 4;   % período [s]
  a0 = 0;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 8 ./ (pi^2 * n.^2) .* mod(n, 2) .* (1 - 2 * mod(floor((n - 1) / 2), 2));   % coeficientes de sen nω0t
  printf('v2(t) = %s V\n', '$\dfrac{8}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{(-1)^{(n-1)/2}}{n^2}\,\text{sen}\dfrac{n\pi t}{2}$');
  printf('a1…a5 = %s\n', texto(limpio(an(1:5))));
  printf('b1…b5 = %s\n', texto(limpio(bn(1:5))));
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
