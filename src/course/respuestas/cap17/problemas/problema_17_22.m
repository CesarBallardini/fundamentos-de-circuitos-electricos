function problema_17_22()
  % Problema 17.22 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampas en V de 4∣t∣ para ∣t∣ < 1, T = 4 s.
  % Par: an = 4 [sen w/w + (cos w - 1)/w^2], w = n pi/2.
  T = 4;   % período [s]
  a0 = 1;   % valor medio (cd)
  an = @(n) 8 * sin(n * pi / 2) ./ (n * pi) + 16 * (cos(n * pi / 2) - 1) ./ (n * pi).^2;   % coeficientes de cos nω0t
  bn = @(n) 0 * n;   % coeficientes de sen nω0t
  printf('a0 = %s\n', texto(a0));
  printf('an = %s\n', '$\dfrac{8}{n\pi}\,\text{sen}\dfrac{n\pi}{2} + \dfrac{16}{n^2\pi^2}\left(\cos\dfrac{n\pi}{2} - 1\right)$');
  printf('bn = %s\n', texto(0));
  printf('a1…a4 = %s\n', texto(limpio(an(1:4))));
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
