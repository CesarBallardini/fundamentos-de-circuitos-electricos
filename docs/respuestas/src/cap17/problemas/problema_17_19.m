function problema_17_19()
  % Problema 17.19 (Alexander y Sadiku, 3.ª ed., sección 17.3): triángulos de base 2 s con vértice en t = 1, T = 4 s.
  % f(t) = g(t - 1), con g(u) = 1 - |u| par; A = 1.
  T = 4;   % período [s]
  a0 = 0.25;   % valor medio (cd)
  an = @(n) 4 * (1 - cos(n * pi / 2)) .* cos(n * pi / 2) ./ (n * pi).^2;   % coeficientes de cos nω0t
  bn = @(n) 4 * (1 - cos(n * pi / 2)) .* sin(n * pi / 2) ./ (n * pi).^2;   % coeficientes de sen nω0t
  printf('f(t) = %s\n', '$\dfrac{A}{4} + \displaystyle\sum_{n=1}^{\infty}\dfrac{4A}{n^2\pi^2}\left(1 - \cos\dfrac{n\pi}{2}\right)\cos\dfrac{n\pi(t - 1)}{2}$');
  printf('a1…a4 = %s\n', texto(limpio(an(1:4))));
  printf('b1…b4 = %s\n', texto(limpio(bn(1:4))));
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
