function problema_17_55()
  % Problema 17.55 (Alexander y Sadiku, 3.ª ed., sección 17.6): seno rectificado en media onda, serie exponencial.
  % cn = (1 + (-1)^n)/(2 pi (1 - n^2)) para n distinto de 1; c1 = -j/4.
  T = 2 * pi;   % período [s]
  c0 = 1 / pi;   % valor medio (cd)
  cn = @(n) (n == 1) * (-0.25j) + (n ~= 1) .* (1 + (-1).^n) ./ (2 * pi * (1 - n.^2 + (n == 1)));   % coeficientes complejos (n >= 1)
  printf('cn = %s\n', '$\dfrac{1 + (-1)^n}{2\pi(1 - n^2)}$, $n \neq \pm 1$; $c_{\pm 1} = \mp\dfrac{j}{4}$');
  printf('c0 = %s\n', texto(limpio(c0)));
  printf('c1…c4 = %s\n', texto(limpio(cn(1:4))));
  printf('i(t) = %s\n', '$\dfrac{1}{\pi} - \dfrac{j}{4}\left(e^{jt} - e^{-jt}\right) + \displaystyle\sum_{n\ \text{par} \neq 0}\dfrac{e^{jnt}}{\pi(1 - n^2)}$');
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
