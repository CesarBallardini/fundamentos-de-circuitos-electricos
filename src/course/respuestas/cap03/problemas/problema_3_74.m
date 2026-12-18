function problema_3_74()
  % Problema 3.74 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección con valores literales.
  % R por inspección con valores literales, escrita como texto (figura 3.118).
  lazos = {{'R1', 'R4', 'R6'}, {'R2', 'R4', 'R5'}, {'R6', 'R7', 'R8'}, {'R3', 'R5', 'R8'}};
  fuentes = {'V1', '−V2', 'V3', 'V2 − V4'};   % subidas de tensión en el sentido horario de cada lazo
  for k = 1:numel(lazos)
    texto = '';
    for j = 1:numel(lazos)
      if j == k
        signo = '+';
        termino = sprintf('(%s)i%d', strjoin(lazos{k}, ' + '), k);
      else
        comunes = intersect(lazos{k}, lazos{j});
        if isempty(comunes)
          continue
        end
        signo = '−';
        termino = sprintf('%si%d', comunes{1}, j);
      end
      if isempty(texto) && strcmp(signo, '+')
        texto = termino;
      elseif isempty(texto)
        texto = [signo termino];
      else
        texto = [texto ' ' signo ' ' termino];
      end
    end
    printf('lazo %d = %s = %s\n', k, texto, fuentes{k});
  end
end
