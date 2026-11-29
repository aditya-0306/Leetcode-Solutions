
class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        graph = defaultdict(list)
        in_degree = {recipe: len(ing) for recipe, ing in zip(recipes, ingredients)}
        
        for recipe, ing_list in zip(recipes, ingredients):
            for item in ing_list:
                graph[item].append(recipe)
                
        queue = deque(supplies)
        possible = []
        
        while queue:
            curr = queue.popleft()
            for nxt_recipe in graph[curr]:
                in_degree[nxt_recipe] -= 1
                if in_degree[nxt_recipe] == 0:
                    possible.append(nxt_recipe)
                    queue.append(nxt_recipe)
                    
        return possible
        