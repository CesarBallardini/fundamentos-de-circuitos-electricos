function problema_17_26()
  % Problema 17.26 (Alexander y Sadiku, 3.ª ed., sección 17.3): escalones 5, 10, 5 y dos segundos en cero, T = 5 s.
  % Par: an = -10 (sen(2 n pi/5) + sen(4 n pi/5))/(n pi).
  T = 5;   % período [s]
  a0 = 4;   % valor medio (cd)
  an = @(n) -10 ./ (n * pi) .* (sin(2 * n * pi / 5) + sin(4 * n * pi / 5));   % coeficientes de cos nω0t
  bn = @(n) 0 * n;   % coeficientes de sen nω0t
  printf('f(t) = %s\n', '$4 - \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}(2n\pi/5) + \text{sen}(4n\pi/5)}{n}\cos\dfrac{2n\pi t}{5}$');
  printf('a1…a5 = %s\n', texto(limpio(an(1:5))));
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
