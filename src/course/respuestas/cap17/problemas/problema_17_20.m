function problema_17_20()
  % Problema 17.20 (Alexander y Sadiku, 3.ª ed., sección 17.3): trapecio de altura 4, T = 6 s.
  % an = 24 (cos(2 n pi/3) - cos(n pi/3))/(n pi)^2; las pares se anulan.
  T = 6;   % período [s]
  a0 = 2;   % valor medio (cd)
  an = @(n) 24 * (cos(2 * n * pi / 3) - cos(n * pi / 3)) ./ (n * pi).^2;   % coeficientes de cos nω0t
  bn = @(n) 0 * n;   % coeficientes de sen nω0t
  printf('f(t) = %s\n', '$2 + \dfrac{24}{\pi^2}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2n\pi/3) - \cos(n\pi/3)}{n^2}\cos\dfrac{n\pi t}{3}$');
  printf('a1, a3, a5 = %s\n', texto(limpio(an([1 3 5]))));
  printf('f(2) con cd y n = 1, 3, 5 = %s\n', texto(a0 + sum(an([1 3 5]) .* cos([1 3 5] * pi / 3 * 2))));
  printf('f(2) exacto = %s\n', texto(4));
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
