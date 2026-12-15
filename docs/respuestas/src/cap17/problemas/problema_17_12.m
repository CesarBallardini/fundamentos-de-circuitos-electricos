function problema_17_12()
  % Problema 17.12 (Alexander y Sadiku, 3.ª ed., sección 17.2): arcos de parábola t(2π − t), T = 2π.
  % v = t (2 pi - t): a0 = 2 pi^2/3, an = -4/n^2, bn = 0.
  T = 2 * pi;   % período [s]
  a0 = 2 * pi^2 / 3;   % valor medio (cd)
  an = @(n) -4 ./ n.^2;   % coeficientes de cos nω0t
  bn = @(n) 0 * n;   % coeficientes de sen nω0t
  printf('v(t) = %s V\n', '$\dfrac{2\pi^2}{3} - 4\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos nt}{n^2}$');
  printf('a0 = %s V\n', texto(a0));
  printf('a1…a3 = %s\n', texto(limpio(an(1:3))));
  printf('b1…b3 = %s\n', texto(limpio(bn(1:3))));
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
