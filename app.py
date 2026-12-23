import gradio as gr
from logic import validate_login, get_movies_for_ui, insert_movie,link_movie_genre, link_movie_actor, insert_genre, insert_actor, insert_director, get_all_movies, get_all_movies_raw, get_all_directors, get_all_actors, get_all_genres, delete, update_movie

# This function handles what happens when you click 'Login'
def handle_login(username, password):
    if validate_login(username, password):
        # If true: Hide login, show dashboard, clear error
        return gr.update(visible=False), gr.update(visible=True), ""
    else:
        # If false: Keep login visible, keep dashboard hidden, show error
        return gr.update(visible=True), gr.update(visible=False), "Invalid Username or Password"

with gr.Blocks() as demo:
   # --- SECTION 1: LOGIN ---
    with gr.Column(visible=True) as login_section:
        gr.Markdown("# 🔐 Project Login")
        with gr.Row(): # Putting inputs in a row makes them side-by-side
            user_input = gr.Textbox(label="Username", scale=1)
            pass_input = gr.Textbox(label="Password", type="password", scale=1)
        login_btn = gr.Button("Login", variant="primary") # 'primary' makes it blue/bold
        error_msg = gr.Markdown()

    # --- SECTION 2: DASHBOARD (Hidden) ---
    with gr.Column(visible=False) as dashboard_section:
        gr.Markdown("# 🎬 Movie Database Management")
        
        with gr.Tabs():
            # TAB 1: SEARCH AND DISPLAY
            with gr.TabItem("🔍 Search & Display"):
                    
                    # TAB 1.1: SEARCH
                    with gr.Row(): # Keeps search bar and button on the same line
                        search_input = gr.Textbox(label="Search by Title or Actor", scale=4)
                        search_btn = gr.Button("🔍 Search", variant="primary", scale=1)
                        
                    result_table = gr.Dataframe(
                    headers=["Title", "Director", "Genres", "Actors"],
                    label="Search Results",
                    )
                    search_btn.click(get_movies_for_ui,inputs=[search_input],outputs=[result_table])

                    gr.Markdown("## Current Tables")

                    # TAB 1.2: RAW MOVIES TABLE
                    with gr.TabItem("🎬 Movies"):
                        m_load = gr.Button("Load Movies Table", variant="primary")
                        m_table = gr.Dataframe(headers=["Movie ID", "Title", "Year", "Duration", "Language", "Director ID"])
                        m_load.click(get_all_movies_raw, inputs=[], outputs=[m_table])

                    # TAB 1.3: DIRECTORS TABLE
                    with gr.TabItem("👤 Directors"):
                        d_load = gr.Button("Load Directors Table", variant="primary")
                        # Matching your schema order: ID, Name, Nationality, Birth Year
                        d_table = gr.Dataframe(headers=["Director ID", "Name", "Nationality", "Birth Year"])
                        d_load.click(get_all_directors, inputs=[], outputs=[d_table])

                    # TAB 1.4: ACTORS TABLE
                    with gr.TabItem("🎭 Actors"):
                        a_load = gr.Button("Load Actors Table", variant="primary")
                        # Matching your schema order: ID, Name, Birth Year, Nationality
                        a_table = gr.Dataframe(headers=["Actor ID", "Name", "Birth Year", "Nationality"])
                        a_load.click(get_all_actors, inputs=[], outputs=[a_table])

                    # TAB 1.5: GENRES TABLE
                    with gr.TabItem("🏷️ Genres"):
                        g_load = gr.Button("Load Genres Table", variant="primary")
                        g_table = gr.Dataframe(headers=["Genre ID", "Genre Name"])
                        g_load.click(get_all_genres, inputs=[], outputs=[g_table])

            # TAB 2: INSERTION
            with gr.TabItem("➕ Insertion"):
                with gr.Tabs():

                    # TAB 2.1: INSERT MOVIES
                    with gr.TabItem("➕ Add Movie"):
                        with gr.Row():
                            in_id = gr.Number(label="Movie ID", precision=0)
                            in_title = gr.Textbox(label="Movie Title")
                        with gr.Row():
                            in_year = gr.Number(label="Year", precision=0)
                            in_dur = gr.Number(label="Duration (min)", precision=0)
                            in_lang = gr.Textbox(label="Language")
                            in_dir = gr.Number(label="Director ID", precision=0)
                            
                        insert_btn = gr.Button("Insert Movie", variant="primary")
                        insert_status = gr.Markdown()
                        insert_btn.click(insert_movie,inputs=[in_id, in_title, in_year, in_dur, in_lang, in_dir],outputs=[insert_status])
                    
                    # TAB 2.2: INSERT DIRECTORS
                    with gr.TabItem("👤 Directors"):
                        with gr.Row():
                            d_id = gr.Number(label="Director ID", precision=0)
                            d_name = gr.Textbox(label="Director Name")
                        with gr.Row():
                            d_nat = gr.Textbox(label="Nationality") 
                            d_birth = gr.Number(label="Birth Year", precision=0)
                        d_btn = gr.Button("Add Director", variant="primary")
                        d_out = gr.Markdown()
                        d_btn.click(insert_director, inputs=[d_id, d_name, d_nat, d_birth], outputs=[d_out])

                    # TAB 2.3: INSERT GENRES
                    with gr.TabItem("🏷️ Genres"):
                        g_id = gr.Number(label="Genre ID", precision=0)
                        g_name = gr.Textbox(label="Genre Name")
                        g_btn = gr.Button("Add Genre", variant="primary")
                        g_out = gr.Markdown()
                        g_btn.click(insert_genre, inputs=[g_id, g_name], outputs=[g_out])

                    # TAB 2.4: INSERT ACTORS
                    with gr.TabItem("🎭 Actors"):
                        with gr.Row():
                            act_id = gr.Number(label="Actor ID", precision=0)
                            act_name = gr.Textbox(label="Actor Name")
                        with gr.Row():
                            act_birth = gr.Number(label="Birth Year", precision=0)
                            act_nat = gr.Textbox(label="Nationality")
                        act_btn = gr.Button("Add Actor", variant="primary")
                        act_out = gr.Markdown()
                        act_btn.click(insert_actor, inputs=[act_id, act_name, act_birth, act_nat], outputs=[act_out])

                    # TAB 2.5: JUNCTION LINKS
                    with gr.TabItem("🔗 Link Data"):
                        gr.Markdown("### Connect Movies to Genres/Actors")
                        with gr.Row():
                            m_id_link = gr.Number(label="Movie ID", precision=0)
                            target_id = gr.Number(label="Genre/Actor ID", precision=0)
                            role_in = gr.Textbox(label="Role Name (For Actors Only)")
                        link_g_btn = gr.Button("Link to Genre", variant="primary")
                        link_a_btn = gr.Button("Link to Actor", variant="primary")
                        link_out = gr.Markdown()
                        
                        # Genre only needs 2 inputs, Actor needs 3
                        link_g_btn.click(link_movie_genre, inputs=[m_id_link, target_id], outputs=[link_out])
                        link_a_btn.click(link_movie_actor, inputs=[m_id_link, target_id, role_in], outputs=[link_out])
            
            # TAB 3: DISPLAY ALL MOVIES
            with gr.TabItem("📊 Display Data"):
                gr.Markdown("### View All Movies (Grouped Under Movie_ID & Ordered Under Title)")
                display_btn = gr.Button("Load Database", variant="primary")
                
                display_table = gr.Dataframe(
                headers=["Movie ID", "Title", "Year", "Director", "Genres", "Actors"],
                label="Database Records",
                )
                
                display_btn.click(get_all_movies, inputs=[], outputs=[display_table])
            
            # TAB 4: DELETE OPERATION
            with gr.TabItem("🗑️ Delete Data"):
                gr.Markdown("### Delete a Record from Any Table")
                with gr.Row():
                    del_table = gr.Dropdown(
                        choices=["Movies", "Directors", "Actors", "Genres"], 
                        label="Select Table"
                    )
                    del_id = gr.Number(label="Target ID", precision=0)
                
                del_btn = gr.Button("Delete Record", variant="primary")
                del_out = gr.Markdown()
                
                # --- DELETE LOGIC ---
                del_btn.click(
                    delete, 
                    inputs=[del_table, del_id], 
                    outputs=[del_out]
                )

            # TAB 5: UPDATE OPERATION
            with gr.TabItem("✏️ Update Data"):
                gr.Markdown("### Update Movie Details")
                
                # The Condition (WHERE clause)
                with gr.Row():
                    cond_col = gr.Dropdown(
                        choices=["Movie ID", "Title", "Release Year", "Duration", "Language"], 
                        label="WHERE (Condition Column)"
                    )
                    cond_val = gr.Textbox(label="EQUALS (Condition Value)")
                
                # The Update (SET clause)
                with gr.Row():
                    update_col = gr.Dropdown(
                        choices=[ "Title", "Release Year", "Duration", "Language"], 
                        label="SET (Column to Update)"
                    )
                    new_val = gr.Textbox(label="TO (New Value)")
                    
                upd_btn = gr.Button("Execute Update", variant="primary")
                upd_out = gr.Markdown()
                
                # --- UPDATE LOGIC ---
                upd_btn.click(
                    update_movie, 
                    inputs=[cond_col, cond_val, update_col, new_val], 
                    outputs=[upd_out]
                )

    login_btn.click(handle_login, inputs=[user_input, pass_input], outputs=[login_section, dashboard_section, error_msg])

# Launch the app
if __name__ == "__main__":
    demo.launch(share=True)